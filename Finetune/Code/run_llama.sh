#!/usr/bin/env bash
set -e

#MODEL=/home/tran.xuan.tien/Code/dathoc/model/qwen-0.5b-gguf/Qwen2.5-0.5B-Instruct-Q4_K_M.gguf
#MODEL=/home/tran.xuan.tien/Code/dathoc/llama.cpp/Qwen2.5-0.5B-Instruct-merged.Q4_K_M.gguf
#MODEL=/home/tran.xuan.tien/Code/dathoc/model/qwen3-0.6b-gguf/Qwen_Qwen3-0.6B-Q4_K_M.gguf
#MODEL=/home/tran.xuan.tien/Code/dathoc/model/Qwen_Qwen3-1.7B-Q4_K_M.gguf
MODEL=/home/tran.xuan.tien/Code/dathoc/Finetune/MyModel-Q4_K_M.gguf
#MODEL=/home/tran.xuan.tien/Code/dathoc/Finetune/MyModel-Q4_K_M.gguf
PROMPT_FILE="./prompt3.txt"
THREADS=16
TOKENS=1000

# Nếu build kèm OpenBLAS, tránh oversubscription
export OPENBLAS_NUM_THREADS=1

echo "=== Running llama-cli ==="
echo "Model:   $MODEL"
echo "Prompt:  $PROMPT_FILE"
echo "Threads: $THREADS"
echo "Tokens:  $TOKENS"
echo "=========================="

# Không dùng chat template -> không vào interactive mode
/usr/bin/time -f "WALL: %E | MAX RSS: %M KB" \
../llama.cpp/build/bin/llama-cli \
  -m "$MODEL" \
  -t "$THREADS" \
  -n "$TOKENS" \
  -f "$PROMPT_FILE" \
  --no-warmup \
  </dev/null 2>&1 | tee output.txt

echo
echo "=== Benchmarking speed ==="
../llama.cpp/build/bin/llama-bench \
  -m "$MODEL" \
  -t "$THREADS" \
  -p 2048 \
  -n "$TOKENS" \
  -b 1536 \
  -ub 512 \
  | tee bench.txt
