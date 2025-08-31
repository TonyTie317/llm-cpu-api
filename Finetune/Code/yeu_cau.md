Đề 4: cho LLM AI Intern Test
Level: Entry
Để LLM AI Test Entry intern, e đọc xem phù hợp thì làm. Test sẽ không tính vào thu nhập. Khi e pass sẽ ký hợp
đồng với khách hàng.
Deadline: 17h thứ... tuần .., e gửi anh kết quả cuối. Zalo anh, 0983308279
Cách làm video báo cáo kết quả công việc (không cần viết doc, ko cần email), e tham khảo đây:
https://drive.google.com/file/d/1jAQe8VMdMPeJepuTwP5aKqmSq7G9Q12z/view?usp=sharing
Bạn tham khảo yêu cầu này, Xây dựng LLM cho cpu (dạng gguf) để reasoning text từ kết quả các chu trình trước
đó, ra một mẫu trả lời hoàn bảo cho người dùng cuối, và bạn lập một kế hoạch làm trong 3 ngày tới.
Cụ thể:
Mục tiêu:
- Tạo llm đa ngôn ngữ, có support tiếng Việt, cho cpu, gguf, 1 version 4 bit, 1 version 8 bit, tốc độ 50-100
token/giây, output trả về từ 1-6 giây, với cpu n_thread=24-48 luồng. Input mẫu promt dưới, Ouput ví dụ
dưới (ước lượng toàn output cỡ 500-600 token)
- Có thể tham khảo tốc độ từ Qwen, Llama, Gemma (dạng gguf)
- Model sẽ chạy offline và đảm bảo an ninh thông tin
- Dự kiến 3 ngày, nhanh 2 ngày, gửi lại doc giải thích, llm model 1 version 4 bit, 1 version 8 bit, docker và
sourcode
- INPUT json và OUTPUT text gen ví dụ bạn xem ở dưới
Output bài Test
- llm model 1 version 4 bit, 1 version 8 bit, doc giải thích, docker và sourcode
Gợi ý tiến hành:
1. Cài đặt môi trường, tải mô hình và thử. 1–2 giờ
2. Chạy thử nghiệm prompt. 1 giờ
3. Fine-tune (nếu có). 2–6 giờ
4. Kiểm thử, điều chỉnh prompt. 2–4 giờ
5. Đóng gói API, 1–2 giờ

INPUT
Một số mẫu prompt input:
Giá trị tron màu cam là sẽ có bên thứ 3 đưa thông tin vào, bạn cứ giả sử sample trước, khi bạn làm model.
INPUT Ví dụ input 1: Generate text với DỮ LIỆU ĐỊNH LƯỢNG
### BỐI CẢNH
Bạn là một chuyên gia phân tích đầu tư cao cấp tại một quỹ đầu tư lớn. Nhiệm vụ của bạn là xem xét các kết quả
định giá đã được tính toán bởi bộ phận định lượng và viết một báo cáo tổng hợp súc tích, chuyên nghiệp để trình
bày cho ban lãnh đạo.
### DỮ LIỆU ĐỊNH LƯỢNG
Dưới đây là kết quả phân tích và định giá cho công ty ABC, ngày [dd/mm/yyyy]:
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

Tập dượt ENTRY TEST cho INTERN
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
### YÊU CẦU
Dựa trên các dữ liệu trên, hãy thực hiện:
1. **Tổng hợp và viết lại thành một bản nhận định chuyên nghiệp**: Diễn giải các kết quả định giá bằng văn xuôi
một cách mạch lạc, logic. Tránh lặp lại các con số một cách máy móc.
2. **Đưa ra mức định giá hợp lý và nhận định**: Từ các kết quả DCF và so sánh P/E, hãy kết luận một khoảng
giá trị hợp lý cho cổ phiếu và cho biết liệu công ty đang được định giá cao hay thấp so với giá trị nội tại và so với
ngành.
3. **Đề xuất chiến lược đầu tư trong 6 tháng tới**: Dựa trên nhận định về định giá, hãy đưa ra một khuyến nghị
đầu tư rõ ràng (ví dụ: Mua, Bán, Nắm giữ) kèm theo lý do ngắn gọn.
Văn phong chuyên nghiệp, tự tin và tập trung vào kết quả.
INPUT Ví dụ input 2: Generate text với DỮ LIỆU ĐỊNH LƯỢNG VÀ TIN TỨC
### DỮ LIỆU ĐỊNH LƯỢNG
Dưới đây là kết quả phân tích và định giá cho công ty ABC, ngày [dd/mm/yyyy]:
{
"ten_cong_ty": "Công ty Cổ phần ABC",
"analysis_summary": {
"valuation": {

Tập dượt ENTRY TEST cho INTERN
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
### DỮ LIỆU TIN TỨC
{
"title": "Ngành thép Việt Nam phục hồi mạnh mẽ trong năm 2025",
"summary": "Năm 2025, ngành thép Việt Nam phục hồi mạnh mẽ sau giai đoạn khó khăn, với tốc độ tăng
trưởng dự kiến đạt 6–7% mỗi năm. Các doanh nghiệp đầu ngành như Hòa Phát, Hoa Sen và Nam Kim dẫn dắt
thị trường nội địa và xuất khẩu. Nhu cầu tăng nhờ đô thị hóa và công nghiệp hóa.",
"source": [
"https://qpcons.vn/toan-canh-nganh-thep-viet-nam-nam-2025-hoi-phuc-va-tang-truong-on-dinh/?utm_source=cha
tgpt.com"
],
"tags": [
"thép",
"Việt Nam",
"phục hồi",
"xuất khẩu"
]
}
### YÊU CẦU
Dựa trên các dữ liệu trên, hãy thực hiện:
1. **Tổng hợp và viết lại thành một bản nhận định chuyên nghiệp**: Diễn giải các kết quả định giá bằng văn xuôi
một cách mạch lạc, logic. Tránh lặp lại các con số một cách máy móc.
2. **Đưa ra mức định giá hợp lý và nhận định**: Từ các kết quả DCF và so sánh P/E, hãy kết luận một khoảng
giá trị hợp lý cho cổ phiếu và cho biết liệu công ty đang được định giá cao hay thấp so với giá trị nội tại và so với
ngành.
3. **Đề xuất chiến lược đầu tư trong 6 tháng tới**: Dựa trên nhận định về định giá, hãy đưa ra một khuyến nghị
đầu tư rõ ràng (ví dụ: Mua, Bán, Nắm giữ) kèm theo lý do ngắn gọn.
INPUT Ví dụ input 3:Generate text với DỮ LIỆU ĐỊNH LƯỢNG so sánh nhiều tổ chức
### DỮ LIỆU ĐỊNH LƯỢNG
{
"ten_cong_ty": "Công ty Cổ phần ABC",
"analysis_summary": {
"valuation": {
"level": "REASONABLE",
"note": "P/E is 15.0x, compared to industry average of 14.5x.",

Tập dượt ENTRY TEST cho INTERN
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
},
{
"ten_cong_ty": "Công ty Cổ phần DEF",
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
},
{
"ten_cong_ty": "Công ty Cổ phần GIK",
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

Tập dượt ENTRY TEST cho INTERN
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
"gia_thi_truong_hien_tai": "95,000 VND"
}
Tôi muốn nhờ bạn:
- Tổng hợp và viết lại văn xuôi so sánh 3 tổ chức cho đẹp
- Bạn đưa ra mức định giá hợp lý và nhận định từng công ty đang được định giá cao / thấp.
- Bạn đưa ra chiến lược đầu tư 6 tháng tới của công ty đáng đầu tư nhất
OUTPUT Ví dụ 1: tiếng Việt
Chào bạn, chung tôi có tổng hợp về TIKI, Shopee, VinSpeed như sau.
Kết luận:
MUA XYZ.
BÁO CÁO PHÂN TÍCH VÀ KHUYẾN NGHỊ ĐẦU TƯ CỔ PHIẾU XYZ
1. Tổng hợp kết quả định giá:
Dựa trên các phân tích định lượng, giá trị nội tại của Công ty Cổ phần Bán lẻ Kỹ thuật số XYZ đã được xác định
thông qua hai phương pháp chính. Phương pháp chiết khấu dòng tiền tự do (DCF), với giả định WACC là 12%
và tốc độ tăng trưởng ổn định dài hạn là 3%, cho ra mức giá trị hợp lý là 82,000 VND/cổ phiếu. Đồng thời, khi so
sánh với các doanh nghiệp cùng ngành, chỉ số P/E của XYZ hiện là 18.0, thấp hơn mức trung bình ngành là
22.0, cho thấy cổ phiếu đang có mức định giá tương đối hấp dẫn so với các đối thủ cạnh tranh.
2. Nhận định về mức định giá:
Cả hai phương pháp phân tích đều cho thấy một tín hiệu tích cực. Với giá thị trường hiện tại là 65,000 VND, cổ
phiếu XYZ đang được giao dịch thấp hơn đáng kể so với giá trị nội tại ước tính theo mô hình DCF (thấp hơn
~26%). Hơn nữa, mức P/E thấp hơn trung bình ngành cũng củng cố cho nhận định rằng cổ phiếu đang bị thị
trường định giá thấp.
3. Chiến lược đầu tư đề xuất (6 tháng tới):
Khuyến nghị: MUA.
Cổ phiếu XYZ cho thấy tiềm năng tăng giá rõ ràng trong trung hạn khi thị trường nhận ra giá trị thực của công ty.
Chúng tôi đề xuất chiến lược mua vào tại vùng giá hiện tại với mục tiêu giá trong 6 tháng tới là 80,000 - 85,000
VND/cổ phiếu. Rủi ro chính cần theo dõi là các biến động của ngành bán lẻ và áp lực cạnh tranh.
OUTPUT Ví dụ 1b: tiếng Tây Ban Nha
Hola, hemos resumido TIKI, Shopee y VinSpeed de la siguiente manera.
Conclusión:
COMPRE XYZ.
INFORME DE ANÁLISIS Y RECOMENDACIÓN DE INVERSIÓN DE LAS ACCIONES DE XYZ
1. Resumen de los resultados de la valoración:
Con base en un análisis cuantitativo, el valor intrínseco de XYZ Digital Retail Joint Stock Company se ha
determinado mediante dos métodos principales. El método de descuento del flujo de caja libre (DCF),
asumiendo un WACC del 12% y una tasa de crecimiento estable a largo plazo del 3%, arroja un valor razonable
de 82.000 VND por acción. Al mismo tiempo, en comparación con empresas del mismo sector, el PER de XYZ
es actualmente de 18,0, inferior al promedio del sector de 22,0, lo que demuestra que la acción tiene un valor
relativamente atractivo en comparación con la competencia.
2. Análisis de la valoración:
Ambos métodos de análisis muestran una señal positiva. Al precio actual de mercado de 65.000 VND, las
acciones de XYZ cotizan significativamente por debajo de su valor intrínseco estimado según el modelo de flujo

Tập dượt ENTRY TEST cho INTERN
de caja descontado (aproximadamente un 26 % menos). Además, el PER inferior al promedio del sector refuerza
la opinión de que el mercado infravalora la acción.
3. Estrategia de inversión recomendada (próximos 6 meses):
Recomendación: COMPRAR.
Las acciones de XYZ muestran un claro potencial alcista a medio plazo, ya que el mercado reconoce el
verdadero valor de la compañía. Recomendamos una estrategia de compra en el rango de precios actual, con
un precio objetivo de 80.000 a 85.000 VND por acción en los próximos 6 meses. Los principales riesgos a tener
en cuenta son las fluctuaciones en el sector minorista y la presión competitiva.
OUTPUT Ví dụ 1c: tiếng Trung
您好,我们对 TIKI、Shopee 和 VinSpeed 的总结如下。
结论:
买入 XYZ。
XYZ 股票分析报告及投资建议
1. 估值结果总结:
基于定量分析,XYZ 数字零售股份公司的内在价值主要通过两种方法确定。自由现金流 (DCF) 折现法假设加权平
均资本成本 (WACC) 为 12%,长期稳定增长率为 3%,得出的公允价值为 82,000 越南盾/股。同时,与同行业企业
相比,XYZ 目前的市盈率为 18.0,低于行业平均水平 22.0,表明该股与竞争对手相比估值相对具有吸引力。
2. 估值分析:
两种分析方法均显示出积极的信号。当前 XYZ 股票市价为 65,000 越南盾,远低于其基于直流现金流折现法 (DCF)
模型估算的内在价值(低约 26%)。此外,低于行业平均水平的市盈率也强化了市场低估该股的观点。
3. 投资策略推荐(未来 6 个月):
建议:买入。
由于市场认可该公司的真实价值,XYZ 股票在中期内展现出明显的上涨潜力。我们建议在当前价格区间采取买入
策略,未来 6 个月的目标价为每股 80,000 至 85,000 越南盾。需要关注的主要风险是零售行业的波动和竞争压
力。

OUTPUT Ví dụ 2:
Chào bạn, chung tôi có tổng hợp về TIKI, Shopee, VinSpeed như sau.
Kết luận:
MUA TIKI.
------------------
Tiki:
Dự kiến tài sản tăng 10% từ 2022 tới 2025
Chỉ số dòng tiền đầu tư chỉ bằng 1/4 giá trị tài sản: rụi rè đầu tư, hoặc chưa tìm thấy cơ hội tăng vốn.
ROE: cứ 1 đôla đầu tư, bạn thu về 9 đô la sau 1 năm. Hơi kém
PE so với ngành đạt 2/3: kém.
Vẽ chart tăng trưởng tài sản so với độ giảm cashflow
Shopee:
Dự kiến tài sản tăng 10% từ 2022 tới 2025
Chỉ số dòng tiền đầu tư chỉ bằng 1/4 giá trị tài sản: rụi rè đầu tư, hoặc chưa tìm thấy cơ hội tăng vốn.
ROE: cứ 1 đôla đầu tư, bạn thu về 9 đô la sau 1 năm. Hơi kém
PE so với ngành đạt 2/3: kém.
Vẽ chart tăng trưởng tài sản so với độ giảm cashflow
VinSpeed:
Dự kiến tài sản tăng 10% từ 2022 tới 2025
Chỉ số dòng tiền đầu tư chỉ bằng 1/4 giá trị tài sản: rụi rè đầu tư, hoặc chưa tìm thấy cơ hội tăng vốn.
ROE: cứ 1 đôla đầu tư, bạn thu về 9 đô la sau 1 năm. Hơi kém
PE so với ngành đạt 2/3: kém.

Tập dượt ENTRY TEST cho INTERN

Vẽ chart tăng trưởng tài sản so với độ giảm cashflow
Chiến lược đầu tư dự báo:
Thuế Mỹ tăng, nên chắc tay, bỏ Vin, bỏ Shopee, nên MUA Tiki
Nếu bạn là Nhà đầu tư giá trị tăng -Con Bò:
(vẽ chart dự báo 2-3 tháng nếu mua TIKI 200k đô, 1 triệu đô)
Nếu bạn là Nhà đầu tư giá trị giảm -Con Gấu:
(vẽ chart dự báo 2-3 tháng nếu bán TIKI 200k đô, 1 triệu đô)