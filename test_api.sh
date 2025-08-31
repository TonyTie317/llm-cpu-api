#!/bin/bash

# Script test API LLM CPU
# Sử dụng: ./test_api.sh

echo "🧪 Testing LLM CPU API..."
echo "=========================="

# Health check
echo "1. Health check:"
curl -s http://localhost:8002/healthz | jq '.' 2>/dev/null || echo "❌ API không chạy hoặc jq chưa cài"

echo -e "\n2. Text generation test:"
curl -s http://localhost:8002/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Viết đoạn 5 câu về xu hướng ngành thép Việt Nam 2025.",
    "max_tokens": 256
  }' | jq -r '.text' 2>/dev/null || echo "❌ Lỗi generate"

echo -e "\n3. Chat completion test:"
curl -s http://localhost:8002/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "messages": [
      {"role":"user","content":"Dựa trên dữ liệu định lượng dưới đây, hãy viết báo cáo 500-600 tokens theo cấu trúc 3 phần... (paste JSON đề bài) "}
    ],
    "max_tokens": 600
  }' | jq -r '.text' 2>/dev/null || echo "❌ Lỗi chat"

echo -e "\n✅ Test hoàn thành!"
