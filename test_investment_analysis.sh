#!/bin/bash

# Script test phân tích đầu tư với dữ liệu mẫu
# Sử dụng: ./test_investment_analysis.sh

echo "🏦 Testing Investment Analysis API..."
echo "====================================="

# Đọc dữ liệu mẫu
SAMPLE_DATA=$(cat app/prompts/sample_data.json)

echo "1. Health check:"
curl -s http://localhost:8002/healthz | jq '.' 2>/dev/null || echo "❌ API không hoạt động hoặc jq chưa cài"

echo -e "\n2. Test phân tích đầu tư với dữ liệu mẫu:"
curl -s http://localhost:8002/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d "{
    \"messages\": [
      {\"role\":\"system\",\"content\":\"$(cat app/prompts/system_vi.txt)\"},
      {\"role\":\"user\",\"content\":\"### DỮ LIỆU ĐỊNH LƯỢNG\n${SAMPLE_DATA}\n\nHãy viết báo cáo phân tích dựa trên dữ liệu trên.\"}
    ],
    \"max_tokens\": 800,
    \"temperature\": 0.7
  }" | jq -r '.text' 2>/dev/null || echo "❌ Lỗi chat completion"

echo -e "\n3. Test generate với prompt đơn giản:"
curl -s http://localhost:8002/v1/generate \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "Viết đoạn 5 câu về xu hướng ngành thép Việt Nam 2025.",
    "max_tokens": 256
  }' | jq -r '.text' 2>/dev/null || echo "❌ Lỗi generate"

echo -e "\n✅ Test hoàn thành!"
