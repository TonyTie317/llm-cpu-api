# merge_lora.py
import torch
from peft import AutoPeftModelForCausalLM
from transformers import AutoTokenizer

BASE = "/home/tran.xuan.tien/Code/dathoc/model/Qwen3-0.6B-instruct-andres"
ADAPTER_DIR = "/home/tran.xuan.tien/Code/dathoc/Finetune/output"
OUT_MERGED = ADAPTER_DIR + "/merged-fp16"

model = AutoPeftModelForCausalLM.from_pretrained(
    ADAPTER_DIR, device_map="cpu", torch_dtype=torch.float16
)
model = model.merge_and_unload()  # hợp nhất LoRA
tok = AutoTokenizer.from_pretrained(BASE, trust_remote_code=True)

model.save_pretrained(OUT_MERGED)
tok.save_pretrained(OUT_MERGED)
print("Saved:", OUT_MERGED)
