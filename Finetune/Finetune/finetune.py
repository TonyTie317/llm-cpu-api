#!/usr/bin/env python3
# finetune.py — QLoRA SFT cho Qwen2.5-0.5B-Instruct (TRL 0.22.1)

import json
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, TaskType, get_peft_model
from trl import SFTTrainer, SFTConfig

# ======================
# 0) Đường dẫn & model
# ======================
BASE_MODEL = "Qwen/Qwen3-0.6B" 
DATA_PATH  = "/home/tran.xuan.tien/Code/dathoc/data/train1.jsonl"
OUTPUT_DIR = "/home/tran.xuan.tien/Code/dathoc/Finetune/output1"

# ======================
# 1) Dataset split & formatter
# ======================
raw = load_dataset("json", data_files=DATA_PATH)["train"]
spl = raw.train_test_split(test_size=0.1, seed=42)
train_ds, eval_ds = spl["train"], spl["test"]

def to_str(x):
    if x is None:
        return ""
    if isinstance(x, str):
        return x.strip()
    return json.dumps(x, ensure_ascii=False)

# Dùng chat template của Qwen để tạo hội thoại system-user-assistant
def build_chat_text(tokenizer, ex):
    instr = to_str(ex.get("instruction"))
    inp   = to_str(ex.get("input"))
    outp  = to_str(ex.get("output"))

    # System nhắc ngắn gọn về phong cách — không nêu cấu trúc chi tiết để tránh overfit khung
    system_msg = (
        "Bạn là một chuyên gia phân tích đầu tư cao cấp tại một quỹ đầu tư lớn. "
        "Nhiệm vụ của bạn là dựa trên dữ liệu định lượng để viết báo cáo phân tích chuyên nghiệp, "
        "logic mạch lạc, súc tích, có cấu trúc rõ ràng. "
        "Bố cục bắt buộc gồm 3 phần: "
        "1. Tổng hợp kết quả định giá "
        "2. Nhận định về mức định giá "
        "3. Chiến lược đầu tư đề xuất (6 tháng tới). "
        "Không liệt kê toàn bộ số liệu, chỉ chọn số tiêu biểu để minh họa. "
        "Luôn ghi đơn vị tiền tệ đúng (tỷ VND, triệu VND, VND/cp). "
        "Kết thúc bằng một câu kết luận rõ ràng với khuyến nghị duy nhất."
    )
    # User: gộp yêu cầu + dữ liệu làm ngữ cảnh, KHÔNG chèn heading cố định
    user_msg = (
        f"{instr}\n\n"
        f"{inp}"
    )

    # Assistant: chính là văn bản đích cần model học
    assistant_msg = outp

    messages = [
        {"role": "system", "content": system_msg},
        {"role": "user", "content": user_msg},
        {"role": "assistant", "content": assistant_msg},
    ]

    # Qwen3 hỗ trợ chat template: sinh chuỗi huấn luyện đúng định dạng tokenizer của model
    text = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=False  # ta đang dạy tiếp nối đầy đủ có cả assistant response
    )
    return text

# TRL 0.22.x: dùng formatting_func trả về 1 string
def formatting_func(example):
    # Cho phép batch map: example là dict các list => ta trả về list[str] đồng bộ length
    if isinstance(example.get("instruction"), list):
        out = []
        for i in range(len(example["instruction"])):
            ex_i = {k: example[k][i] for k in example}
            out.append(build_chat_text(tokenizer, ex_i))
        return out
    else:
        return build_chat_text(tokenizer, example)


# ======================
# 2) Tokenizer (để save cuối)
# ======================
tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL, use_fast=True, trust_remote_code=True)
tokenizer.padding_side = "right"
if tokenizer.pad_token is None:
    tokenizer.pad_token = tokenizer.eos_token

# ======================
# 3) QLoRA 4-bit
# ======================
bnb_cfg = BitsAndBytesConfig(
    load_in_4bit=True,
    bnb_4bit_quant_type="nf4",
    bnb_4bit_use_double_quant=True,
    bnb_4bit_compute_dtype="bfloat16",
)

model = AutoModelForCausalLM.from_pretrained(
    BASE_MODEL,
    quantization_config=bnb_cfg,
    device_map="auto",
    trust_remote_code=True,
)

lora_cfg = LoraConfig(
    r=16,
    lora_alpha=32,
    lora_dropout=0.05,
    bias="none",
    task_type=TaskType.CAUSAL_LM,
    target_modules=["q_proj","k_proj","v_proj","o_proj","gate_proj","up_proj","down_proj"],
)
model = get_peft_model(model, lora_cfg)

# ======================
# 4) Train config (SFTConfig)
# ======================
train_cfg = SFTConfig(
    output_dir=OUTPUT_DIR,
    num_train_epochs=2,
    per_device_train_batch_size=2,
    gradient_accumulation_steps=8,
    learning_rate=2e-5,
    lr_scheduler_type="cosine",
    warmup_ratio=0.05,
    logging_steps=20,
    save_steps=200,
    eval_strategy="steps",          # <-- đúng cho TRL 0.22.1
    eval_steps=200,
    load_best_model_at_end=True,
    metric_for_best_model="loss",
    greater_is_better=False,
    bf16=True,
    gradient_checkpointing=True,
    optim="paged_adamw_8bit",
    report_to=[],
)

# ======================
# 5) Trainer & Train
# ======================
trainer = SFTTrainer(
    model=model,
    args=train_cfg,
    train_dataset=train_ds,
    eval_dataset=eval_ds,
    formatting_func=formatting_func,
)
trainer.train()

# ======================
# 6) Save adapter + tokenizer
# ======================
trainer.save_model(OUTPUT_DIR)          # lưu LoRA adapter + config
tokenizer.save_pretrained(OUTPUT_DIR)   # lưu tokenizer để dùng infer

# ======================

