from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL_PATH: str = "/models/model.gguf"
    N_THREADS: int = 24                 # chỉnh 24–48 theo máy
    N_CTX: int = 8192                   # context window
    N_BATCH: int = 512
    N_GPU_LAYERS: int = 0               # CPU-only
    USE_MLOCK: bool = True
    SEED: int = -1                      # -1 = random
    # sampling defaults
    TEMPERATURE: float = 0.7
    TOP_P: float = 0.9
    TOP_K: int = 40
    REPEAT_PENALTY: float = 1.1
    MAX_TOKENS: int = 512

settings = Settings()
