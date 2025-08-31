import json

with open('input.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

prompt = f"""Bạn là chuyên gia phân tích đầu tư. Dưới đây là dữ liệu định lượng:
{json.dumps(data, ensure_ascii=False, indent=2)}
Hãy tổng hợp thành một bản nhận định chuyên nghiệp, đưa ra mức định giá hợp lý và đề xuất chiến lược đầu tư 6 tháng tới.
"""

with open('prompt.txt', 'w', encoding='utf-8') as f:
    f.write(prompt)
