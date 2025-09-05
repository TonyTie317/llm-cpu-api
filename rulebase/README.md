### Rulebase NLP cho phân tích đầu tư

Hệ thống xử lý ngôn ngữ tự nhiên (NLP) dựa trên quy tắc, dùng để nhận diện ý định (intent) và trích xuất thông tin từ câu hỏi liên quan đến đầu tư/cổ phiếu. Đầu ra gồm: intent, level kỹ thuật, keyword (mã cổ phiếu) và metadata.

#### Tính năng chính
- Phân loại câu hỏi: stock_analysis, stock_compare, pe_valuation, tradingagent_compare, investment_simulation, query_toplist, out_of_scope
- Trích xuất mã cổ phiếu từ alias/ticker (gazetteer), hỗ trợ regex và fuzzy match
- Ưu tiên quy tắc theo priority, điều kiện `all/any`, ràng buộc `min/max_companies`

#### Cấu trúc
- `engine/`
  - `parser.py`: Lõi Rulebase (load intents/rules, áp dụng extractors, trả về output)
  - `extractors.py`: Gazetteer + regex ticker, extra extractors (amount/months)
  - `normalizer.py`: Chuẩn hóa/khử dấu tiếng Việt
  - `router.py`: Suy ra level từ intent (nếu cần)
- `configs/`
  - `intents.yaml`: Danh sách intent và mô tả/level
  - `rules.yaml`: Tập quy tắc, priority, điều kiện và output
  - `stories.yaml`: Kịch bản (nếu cần mở rộng hội thoại)
- `data/`
  - `gazetteer_vn.json`, `gazetteer_global.json`: Từ điển mã/alias cổ phiếu
  - `synonyms.json`: Nhóm từ khóa đồng nghĩa
- `run_parser.py`: Chạy thử từ CLI
- `requirements.txt`: Thư viện phụ thuộc riêng cho module rulebase

#### Cài đặt nhanh
```bash
pip install -r rulebase/requirements.txt
```

#### Chạy thử
```bash
python rulebase/run_parser.py "Phân tích cổ phiếu Vingroup"
```
Ví dụ đầu ra:
```json
{
  "intent": "stock_analysis",
  "level": "ana-001",
  "keyword": "VIC",
  "meta": {"matched_rule": "r_stock_analysis", "companies_found": ["VIC"]}
}
```

#### Tùy biến quy tắc
- Thêm/sửa intent trong `configs/intents.yaml`
- Thêm/sửa quy tắc trong `configs/rules.yaml` (điều chỉnh `priority`, `when: all/any`, `extractors`, `constraints`, `output`)
- Bổ sung alias/ticker trong `data/gazetteer_*.json`

Mẹo: Quy tắc có `priority` cao sẽ được xét trước. Dùng `keyword_from: companies[0]` hoặc `companies[:]` để tự động gán keyword từ kết quả trích xuất.

#### Kiểm thử (gợi ý)
- Thêm các ca kiểm thử vào `rulebase/tests/`
- Chạy pytest ở root dự án (nếu có cấu hình):
```bash
pytest -q rulebase
```


