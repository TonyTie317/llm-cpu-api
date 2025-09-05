from engine.parser import Rulebase
from pathlib import Path

rb = Rulebase(
    intents_path=Path("configs/intents.yaml"),
    rules_path=Path("configs/rules.yaml"),
    gaz_vn=Path("data/gazetteer_vn.json"),
    gaz_gl=Path("data/gazetteer_global.json")
)

def test_analysis():
    out = rb.parse("Phân tích FPT, nên MUA/BÁN/HOLD?")
    assert out["level"] == "ana-001"
    assert out["keyword"] == "FPT"

def test_compare():
    out = rb.parse("So sánh VNM và HPG giúp tôi")
    assert out["level"] == "comp-001"
    assert set(out["keyword"]) >= {"VNM","HPG"}

def test_pe():
    out = rb.parse("Định giá P/E với báo cáo tài chính đính kèm")
    assert out["level"] == "pe-001"
    assert out["keyword"] == "break pdf"

def test_sim():
    out = rb.parse("Tôi đầu tư 300 triệu vào MWG trong 6 tháng thì lãi/lỗ thế nào?")
    assert out["level"] == "sil-001-3"
    assert out["keyword"] in {"MWG"}

def test_out_of_scope():
    out = rb.parse("Hôm nay nắng bao độ Hà Nội?")
    assert out["level"] == "sorry-001"
