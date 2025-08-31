#!/bin/bash

# Script test hiệu suất với prompt phân tích đầu tư cụ thể
# Sử dụng: ./test_performance.sh

echo "Testing Performance với Prompt Phân tích Đầu tư..."
echo "=================================================="

# Prompt phân tích đầu tư cụ thể (đã escape)
INVESTMENT_PROMPT='<|im_start|>system
Bạn là một chuyên gia phân tích đầu tư cao cấp tại một quỹ đầu tư lớn. 
Nhiệm vụ của bạn là dựa trên dữ liệu định lượng sau để viết báo cáo phân tích súc tích, chuyên nghiệp cho ban lãnh đạo.
<|im_end|>
<|im_start|>user
### DỮ LIỆU ĐỊNH LƯỢNG
{
"company_name": "ABC",
"website": "https://www.mvideo.ru",
"founding_year": 1993,
"number_of_employees": 30000,
"industry_sector": "Retail Electronics",
"headquarters": "Moscow, Russia",
"estimated_assets_last_3_years": {"2022": 4500000000, "2023": 4800000000, "2024": 5100000000},
"estimated_expenses_last_3_years": {"2022": 4200000000, "2023": 4400000000, "2024": 4600000000},
"estimated_profit_last_3_years": {"2022": 120000000, "2023": 150000000, "2024": 180000000},
"estimated_cashflow_invest_last_3_years": {"2022": -150000000, "2023": -180000000, "2024": -200000000},
"financial_ratios": {
"roa": {"2022": 2.7, "2023": 3.1, "2024": 3.5},
"roe": {"2022": 8.5, "2023": 9.8, "2024": 11.0},
"debt_to_asset": {"2022": 0.68, "2023": 0.65, "2024": 0.62},
"debt_to_equity": {"2022": 2.13, "2023": 1.86, "2024": 1.63},
"ebitda": {"2022": 350000000, "2023": 380000000, "2024": 410000000},
"pe_ratio": {"2022": 9.8, "2023": 10.5, "2024": 11.2},
"industry_pe": {"2022": 12.3, "2023": 11.8, "2024": 11.4},
"net_debt": 50,
"free_cash_flow": [100, 150, 200, 250, 300],
"terminal_growth_rate": 0.05,
"discount_rate": 0.12,
"shares_outstanding": 20
},
"analysis_summary": {
"valuation": {
"level": "REASONABLE",
"note": "P/E is 15.0x, compared to industry average of 14.5x.",
"enterprise_value": 1500.0,
"intrinsic_value_per_share": "125,000 VND",
"most_recent_fcff": "150 billion VND",
"wacc": "12%",
"forecast_growth_rate": "5%",
"terminal_growth_rate": "2%",
"equity_value": 1450.0,
"equity_value_per_share": 145.0,
"industry_avg_ev_ebitda": 15.0,
"implied_enterprise_value": 1500.0,
"implied_equity_value": 1450.0
},
"validation": {
"validation_summary": "Tập dượt ENTRY TEST cho INTERN",
"all_methods_consistent": true,
"valuation_range_per_share": "120 - 130",
"recommended_fair_value": 125,
"confidence_level": "High",
"notes": "DCF and multiples are consistent within ±5%"
}
}}

### YÊU CẦU

Hãy viết báo cáo phân tích theo đúng cấu trúc sau, độ dài khoảng 500–600 tokens:

BÁO CÁO PHÂN TÍCH VÀ KHUYẾN NGHỊ ĐẦU TƯ CỔ PHIẾU {company_name}

1. Tổng hợp kết quả định giá
- Diễn giải tình hình tài chính và các chỉ số chính (tài sản, lợi nhuận, ROE/ROA, EBITDA, nợ) bằng văn xuôi logic, chỉ chọn số liệu tiêu biểu để minh họa, tránh liệt kê toàn bộ.
- Trình bày mô hình định giá DCF và các giả định chính (WACC, tăng trưởng dài hạn, terminal growth).
- So sánh nhanh với mức P/E ngành để làm rõ bức tranh tổng quan.

2. Nhận định về mức định giá
- Kết luận xem cổ phiếu hiện tại đang được định giá cao hơn, thấp hơn, hay ngang bằng so với giá trị nội tại.
- So sánh với trung bình ngành để làm rõ mức hấp dẫn.
- Đưa ra khoảng giá trị hợp lý và viết đúng đơn vị: ví dụ "120.000 – 130.000 VND/cp".

3. Chiến lược đầu tư đề xuất (6 tháng tới)
- Chỉ đưa ra MỘT khuyến nghị duy nhất: MUA, BÁN hoặc NẮM GIỮ.
- Nếu MUA: nêu rõ vùng giá mục tiêu (ví dụ: "80.000 – 85.000 VND/cp").
- Nếu NẮM GIỮ hoặc BÁN: giải thích lý do cụ thể.
- Đề cập rủi ro chính cần theo dõi (biến động ngành, cạnh tranh, chi phí vốn).

### ĐỊNH DẠNG OUTPUT
- Văn phong: chuyên nghiệp, tự tin, logic mạch lạc.
- Bố cục: đúng 3 mục lớn như trên.
- Không được liệt kê tất cả số liệu, phải diễn giải thành văn xuôi.
- Tất cả giá trị tiền tệ phải ghi đúng đơn vị (tỷ VND, triệu VND, VND/cp).
- Kết thúc bằng một kết luận rõ ràng với khuyến nghị đầu tư duy nhất.

Hãy suy nghĩ thật kĩ và đưa ra kết quả.
<|im_end|>
<|im_start|>assistant'

# Số lần test
RUNS=3
TOTAL_TIME=0
TOTAL_TOKENS=0

echo "Testing với prompt phân tích đầu tư ($RUNS lần)..."
echo "Prompt length: ${#INVESTMENT_PROMPT} characters"
echo ""

for i in $(seq 1 $RUNS); do
    echo "Run $i/$RUNS:"
    
    # Đo thời gian
    START_TIME=$(date +%s.%N)
    
    # Tạo JSON payload đúng cách
    JSON_PAYLOAD="{\"prompt\":\"$INVESTMENT_PROMPT\",\"max_tokens\":800,\"temperature\":0.7}"
    
    # Gọi API
    RESPONSE=$(curl -s -X POST http://localhost:8002/v1/generate \
        -H "Content-Type: application/json" \
        -d "$JSON_PAYLOAD")
    
    END_TIME=$(date +%s.%N)
    
    # Tính toán thời gian
    DURATION=$(echo "$END_TIME - $START_TIME" | bc -l)
    
    # Lấy thông tin tokens
    COMPLETION_TOKENS=$(echo "$RESPONSE" | grep -o '"completion_tokens":[0-9]*' | cut -d: -f2)
    TOTAL_TOKENS_RUN=$(echo "$RESPONSE" | grep -o '"total_tokens":[0-9]*' | cut -d: -f2)
    
    if [ -n "$COMPLETION_TOKENS" ] && [ -n "$TOTAL_TOKENS_RUN" ]; then
        # Tính tokens per second
        TOKENS_PER_SEC=$(echo "scale=2; $COMPLETION_TOKENS / $DURATION" | bc -l)
        
        echo "  ⏱️  Thời gian: ${DURATION}s"
        echo "  📝 Completion tokens: $COMPLETION_TOKENS"
        echo "  🚀 Tốc độ: ${TOKENS_PER_SEC} tokens/s"
        echo ""
        
        TOTAL_TIME=$(echo "$TOTAL_TIME + $DURATION" | bc -l)
        TOTAL_TOKENS=$(echo "$TOTAL_TOKENS + $COMPLETION_TOKENS" | bc -l)
    else
        echo "  ❌ Lỗi: Không thể lấy thông tin tokens"
        echo "  Response: $RESPONSE"
        echo ""
    fi
done

# Tính trung bình
if [ $RUNS -gt 0 ] && [ $(echo "$TOTAL_TIME > 0" | bc -l) -eq 1 ]; then
    AVG_TIME=$(echo "scale=2; $TOTAL_TIME / $RUNS" | bc -l)
    AVG_TOKENS=$(echo "scale=2; $TOTAL_TOKENS / $RUNS" | bc -l)
    AVG_TOKENS_PER_SEC=$(echo "scale=2; $AVG_TOKENS / $AVG_TIME" | bc -l)
    
    echo " KẾT QUẢ TRUNG BÌNH:"
    echo "======================"
    echo "  🏃  Số lần test: $RUNS"
    echo "  ⏱  Thời gian trung bình: ${AVG_TIME}s"
    echo "  Tokens trung bình: ${AVG_TOKENS}"
    echo "   Tốc độ trung bình: ${AVG_TOKENS_PER_SEC} tokens/s"
    echo ""
    echo "  Hiệu suất: ${AVG_TOKENS_PER_SEC} tokens/second"
    
    # Đánh giá hiệu suất
    if (( $(echo "$AVG_TOKENS_PER_SEC >= 20" | bc -l) )); then
        echo "   Hiệu suất: TỐT (>= 20 tokens/s)"
    elif (( $(echo "$AVG_TOKENS_PER_SEC >= 15" | bc -l) )); then
        echo "   Hiệu suất: KHÁ (15-20 tokens/s)"
    elif (( $(echo "$AVG_TOKENS_PER_SEC >= 10" | bc -l) )); then
        echo "   Hiệu suất: TRUNG BÌNH (10-15 tokens/s)"
    else
        echo "   Hiệu suất: CHẬM (< 10 tokens/s)"
    fi
else
    echo " Không có dữ liệu hợp lệ để tính trung bình"
fi

echo ""
echo " Test hiệu suất hoàn thành!"
