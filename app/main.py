import time
import logging
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from llama_cpp import Llama
from .settings import settings
from pathlib import Path

# Cấu hình logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="LLM-CPU-GGUF API", version="1.0.0")

# --- Load model on startup ---
llm: Llama = None

@app.on_event("startup")
def _load_model():
    global llm
    try:
        model_path = Path(settings.MODEL_PATH)
        logger.info(f"Loading model from: {model_path}")
        
        if not model_path.exists():
            raise FileNotFoundError(f"MODEL_PATH not found: {model_path}")
        
        logger.info(f"Model file size: {model_path.stat().st_size / (1024*1024):.1f} MB")
        
        llm = Llama(
            model_path=str(model_path),
            n_ctx=settings.N_CTX,
            n_threads=settings.N_THREADS,
            n_batch=settings.N_BATCH,
            n_gpu_layers=settings.N_GPU_LAYERS,   # keep 0 for CPU
            use_mlock=settings.USE_MLOCK,
            seed=settings.SEED,
            verbose=True,  # Enable verbose for debugging
        )
        logger.info("✅ Model loaded successfully!")
        
    except Exception as e:
        logger.error(f"❌ Failed to load model: {e}")
        raise e

# --- Schemas ---
class GenerateRequest(BaseModel):
    prompt: str
    max_tokens: int = Field(default=settings.MAX_TOKENS, ge=1, le=8192)
    temperature: float = settings.TEMPERATURE
    top_p: float = settings.TOP_P
    top_k: int = settings.TOP_K
    repeat_penalty: float = settings.REPEAT_PENALTY
    stop: Optional[List[str]] = None

class GenerateResponse(BaseModel):
    text: str
    usage: Dict[str, Any]
    timings_ms: Dict[str, float]
    params: Dict[str, Any]

class ChatMessage(BaseModel):
    role: str   # "system" | "user" | "assistant"
    content: str

class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    max_tokens: int = Field(default=settings.MAX_TOKENS, ge=1, le=8192)
    temperature: float = settings.TEMPERATURE
    top_p: float = settings.TOP_P
    top_k: int = settings.TOP_K
    repeat_penalty: float = settings.REPEAT_PENALTY
    stop: Optional[List[str]] = None
    add_default_system: bool = True

def build_chat_prompt(messages: List[ChatMessage], add_default_system: bool=True) -> str:
    # Simple ChatML-like prompt that works for most instruct GGUFs
    parts = []
    if add_default_system:
        sys_path = Path(__file__).with_name("prompts").joinpath("system_vi.txt")
        system_text = sys_path.read_text(encoding="utf-8") if sys_path.exists() else "You are a helpful assistant."
        parts.append(f"<|system|>\n{system_text}\n")

    for m in messages:
        role = m.role.strip().lower()
        if role == "system":
            parts.append(f"<|system|>\n{m.content}\n")
        elif role == "user":
            parts.append(f"<|user|>\n{m.content}\n")
        elif role == "assistant":
            parts.append(f"<|assistant|>\n{m.content}\n")
        else:
            parts.append(f"<|user|>\n{m.content}\n")
    parts.append("<|assistant|>\n")
    return "".join(parts)

# --- Endpoints ---
@app.get("/healthz")
def healthz():
    if llm is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "status": "ok", 
        "model_path": settings.MODEL_PATH, 
        "threads": settings.N_THREADS,
        "model_loaded": llm is not None
    }

@app.post("/v1/generate", response_model=GenerateResponse)
def generate(req: GenerateRequest):
    if llm is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        t0 = time.time()
        out = llm(
            prompt=req.prompt,
            max_tokens=req.max_tokens,
            temperature=req.temperature,
            top_p=req.top_p,
            top_k=req.top_k,
            repeat_penalty=req.repeat_penalty,
            stop=req.stop or [],
        )
        t1 = time.time()
        
        text = out["choices"][0]["text"]
        usage = {
            "prompt_tokens": out.get("usage", {}).get("prompt_tokens"),
            "completion_tokens": out.get("usage", {}).get("completion_tokens"),
            "total_tokens": out.get("usage", {}).get("total_tokens"),
        }
        timings = out.get("timings", {})
        timings_ms = {
            "prompt_ms": timings.get("prompt_ms", 0.0),
            "predicted_ms": timings.get("predicted_ms", 0.0),
            "wall_ms": (t1 - t0) * 1000.0,
        }
        
        return GenerateResponse(
            text=text,
            usage=usage,
            timings_ms=timings_ms,
            params=req.model_dump(),
        )
    except Exception as e:
        logger.error(f"Error in generate: {e}")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")

@app.post("/v1/chat/completions", response_model=GenerateResponse)
def chat(req: ChatRequest):
    if llm is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        prompt = build_chat_prompt(req.messages, add_default_system=req.add_default_system)
        return generate(GenerateRequest(
            prompt=prompt,
            max_tokens=req.max_tokens,
            temperature=req.temperature,
            top_p=req.top_p,
            top_k=req.top_k,
            repeat_penalty=req.repeat_penalty,
            stop=req.stop
        ))
    except Exception as e:
        logger.error(f"Error in chat: {e}")
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")
