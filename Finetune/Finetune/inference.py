from transformers import pipeline, AutoTokenizer, AutoModelForCausalLM

BASE_OR_ADAPTER = "/home/tran.xuan.tien/Code/dathoc/Finetune/output"          # gốc
# Hoặc test checkpoint cụ thể:
# BASE_OR_ADAPTER = "/home/tran.xuan.tien/Code/dathoc/Finetune/output/checkpoint-19"
# BASE_OR_ADAPTER = "/home/tran.xuan.tien/Code/dathoc/Finetune/output/checkpoint-51"

tok = AutoTokenizer.from_pretrained(BASE_OR_ADAPTER, trust_remote_code=True)
mdl = AutoModelForCausalLM.from_pretrained(BASE_OR_ADAPTER, device_map="auto", torch_dtype="auto")

pipe = pipeline("text-generation", model=mdl, tokenizer=tok)

prompt = Bạn là một chuyên gia phân tích đầu tư cao cấp tại một quỹ đầu tư lớn. 
Nhiệm vụ của bạn là dựa trên dữ liệu định lượng sau để viết báo cáo phân tích súc tích, chuyên nghiệp cho ban lãnh đạo.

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
      "validation_summary": {
        "all_methods_consistent": true,
        "valuation_range_per_share": "120 - 130",
        "recommended_fair_value": 125,
        "confidence_level": "High",
        "notes": "DCF and multiples are consistent within ±5%"
      }
    }
  }
}

### YÊU CẦU
Hãy viết báo cáo phân tích theo đúng cấu trúc sau, độ dài khoảng 500–600 tokens:

BÁO CÁO PHÂN TÍCH VÀ KHUYẾN NGHỊ ĐẦU TƯ CỔ PHIẾU {company_name}

1. **Tổng hợp kết quả định giá**  
   - Tóm tắt tình hình tài chính và các chỉ số chính (tài sản, lợi nhuận, ROE/ROA, EBITDA, nợ).  
   - Nhắc tới mô hình định giá DCF và các giả định (WACC, tăng trưởng dài hạn).  
   - So sánh nhanh với mức P/E ngành.  

2. **Nhận định về mức định giá**  
   - Kết luận xem cổ phiếu hiện tại đang được định giá **cao hơn, thấp hơn, hay ngang bằng** so với giá trị nội tại.  
   - So sánh với trung bình ngành để làm rõ mức hấp dẫn.  
   - Đưa ra khoảng giá trị hợp lý (ví dụ: “120.000 – 130.000 VND/cp”).  

3. **Chiến lược đầu tư đề xuất (6 tháng tới)**  
   - Khuyến nghị cụ thể: **MUA, BÁN hoặc NẮM GIỮ**.  
   - Nếu MUA: nêu vùng giá mục tiêu (ví dụ: “80.000 – 85.000 VND/cp”).  
   - Nếu NẮM GIỮ hoặc BÁN: giải thích lý do.  
   - Đề cập rủi ro chính cần theo dõi (biến động ngành, cạnh tranh, chi phí vốn).  

### ĐỊNH DẠNG OUTPUT
- Văn phong: chuyên nghiệp, tự tin, logic mạch lạc.  
- Bố cục: đúng 3 mục lớn như trên.  
- Không lặp số liệu một cách máy móc; cần diễn giải.  
- Kết thúc bằng một **kết luận rõ ràng với khuyến nghị đầu tư**.  

⚠️ Văn phong: chuyên nghiệp, tự tin, tập trung vào kết quả.  
⚠️ Độ dài: khoảng 500–600 tokens.  



out = pipe(prompt, max_new_tokens=400, do_sample=True, temperature=0.7, top_p=0.9)
print(out[0]["generated_text"])
