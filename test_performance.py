#!/usr/bin/env python3
"""
Script test hiệu suất với prompt phân tích đầu tư
Sử dụng: python3 test_performance.py
"""

import requests
import time
import json
from typing import Dict, Any

# Sửa đường dẫn để chạy từ thư mục llm-cpu-api
BASE_URL = "http://localhost:8002"

def test_health():
    """Kiểm tra API health"""
    try:
        response = requests.get(f"{BASE_URL}/healthz", timeout=10)
        if response.status_code == 200:
            print("✅ API đang hoạt động")
            return True
        else:
            print(f"❌ API health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Không thể kết nối API: {e}")
        return False

def test_performance():
    """Test hiệu suất với prompt phân tích đầu tư"""
    
    # Prompt phân tích đầu tư
    investment_prompt = """<|im_start|>system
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
<|im_start|>assistant"""

    print("🏦 Testing Performance với Prompt Phân tích Đầu tư...")
    print("=" * 50)
    print(f"🧪 Testing với prompt phân tích đầu tư (3 lần)...")
    print(f"Prompt length: {len(investment_prompt)} characters")
    print()

    runs = 3
    total_time = 0
    total_tokens = 0

    for i in range(1, runs + 1):
        print(f"Run {i}/{runs}:")
        
        # Đo thời gian
        start_time = time.time()
        
        try:
            # Gọi API
            payload = {
                "prompt": investment_prompt,
                "max_tokens": 800,
                "temperature": 0.7
            }
            
            response = requests.post(
                f"{BASE_URL}/v1/generate",
                json=payload,
                timeout=120
            )
            
            end_time = time.time()
            duration = end_time - start_time
            
            if response.status_code == 200:
                data = response.json()
                
                # Lấy thông tin tokens
                completion_tokens = data.get("usage", {}).get("completion_tokens", 0)
                total_tokens_run = data.get("usage", {}).get("total_tokens", 0)
                
                if completion_tokens > 0:
                    # Tính tokens per second
                    tokens_per_sec = completion_tokens / duration
                    
                    print(f"  ⏱️  Thời gian: {duration:.2f}s")
                    print(f"  📝 Completion tokens: {completion_tokens}")
                    print(f"  🚀 Tốc độ: {tokens_per_sec:.2f} tokens/s")
                    print()
                    
                    total_time += duration
                    total_tokens += completion_tokens
                else:
                    print(f"  ❌ Lỗi: Không có completion tokens")
                    print(f"  Response: {data}")
                    print()
            else:
                print(f"  ❌ Lỗi HTTP: {response.status_code}")
                print(f"  Response: {response.text}")
                print()
                
        except Exception as e:
            print(f"  ❌ Lỗi: {e}")
            print()

    # Tính trung bình
    if runs > 0 and total_time > 0:
        avg_time = total_time / runs
        avg_tokens = total_tokens / runs
        avg_tokens_per_sec = avg_tokens / avg_time
        
        print("📊 KẾT QUẢ TRUNG BÌNH:")
        print("=" * 25)
        print(f"  🏃‍♂️  Số lần test: {runs}")
        print(f"  ⏱️  Thời gian trung bình: {avg_time:.2f}s")
        print(f"  📝 Tokens trung bình: {avg_tokens:.0f}")
        print(f"  🚀 Tốc độ trung bình: {avg_tokens_per_sec:.2f} tokens/s")
        print()
        print(f"  💡 Hiệu suất: {avg_tokens_per_sec:.2f} tokens/second")
        
        # Đánh giá hiệu suất
        if avg_tokens_per_sec >= 20:
            print("  🟢 Hiệu suất: TỐT (>= 20 tokens/s)")
        elif avg_tokens_per_sec >= 15:
            print("  🟡 Hiệu suất: KHÁ (15-20 tokens/s)")
        elif avg_tokens_per_sec >= 10:
            print("  🟠 Hiệu suất: TRUNG BÌNH (10-15 tokens/s)")
        else:
            print("  🔴 Hiệu suất: CHẬM (< 10 tokens/s)")
    else:
        print("❌ Không có dữ liệu hợp lệ để tính trung bình")

    print()
    print("✅ Test hiệu suất hoàn thành!")

if __name__ == "__main__":
    if test_health():
        test_performance()
    else:
        print("❌ Không thể tiếp tục test. Hãy đảm bảo API đang chạy.")
