# extractor.py
from __future__ import annotations
import json
import regex as re
from pathlib import Path
from typing import Dict, List, Optional, Tuple, Set
from rapidfuzz import process, fuzz
from .normalizer import normalize, lower_nodiac

# --- Patterns & helpers -------------------------------------------------------

# VÍ DỤ ticker 1–5 ký tự HOA (AAPL, FPT, VNM...). Lọc thêm bằng canon_set để tránh USD/VND.
TICKER_RE = re.compile(r"\b[A-Z]{1,5}\b")

# Hợp nhất các biến thể đơn vị tiền
UNIT_ALIASES = {
    "k": 1000,
    "nghìn": 1000, "ngàn": 1000,
    "m": 1000000, "triệu": 1000000,
    "bn": 1000000000, "b": 1000000000,
    "tỷ": 1000000000, "tỉ": 1000000000,
    "million": 1000000, "billion": 1000000000,
}

CURRENCY_ALIASES = {
    "vnd": "VND",
    "đ": "VND",
    "₫": "VND",
    "usd": "USD",
    "$": "USD",
    "us$": "USD",
}

# Cụm chỉ thời gian “trong/sau/khoảng … tháng”, hỗ trợ khoảng 3–6, 3-6, 3 đến 6
MONTH_SPAN_RE = re.compile(
    r"""(?:
            trong\s*vòng|trong|sau|khoảng|tầm|~|(?:trong\s*?:)?   # từ khóa
        )?\s*
        (?P<m1>\d{1,2})
        (?:\s*[-–—~tođến]+\s*(?P<m2>\d{1,2}))?                    # khoảng
        \s*tháng
        (?:\s*(?:tới|nữa))?
    """,
    re.I | re.X,
)

AMOUNT_RE = re.compile(
    r"""
    (?P<prefix>\$|US\$|)?
    \s*
    (?P<num>
        (?:\d{1,3}(?:[.,\s]\d{3})+|\d+)
        (?:[.,]\d+)?                 # phần thập phân
    )
    \s*
    (?P<unit>k|nghìn|ngàn|m|triệu|bn|b|tỷ|tỉ|million|billion)?
    \s*
    (?P<cur>vnd|đ|₫|usd|\$|us\$)?
    """,
    re.I | re.X,
)

def _to_number(num_str: str) -> float:
    # Chấp nhận "1.234,56" hoặc "1,234.56" hoặc "1234.56"
    s = num_str.replace(" ", "")
    if s.count(",") and s.count("."):
        # giả định dấu ngăn nhóm là cái xuất hiện đầu tiên
        if s.find(",") < s.find("."):
            s = s.replace(",", "")
        else:
            s = s.replace(".", "").replace(",", ".")
    else:
        s = s.replace(",", "")
    try:
        return float(s)
    except ValueError:
        return float("nan")

# --- Gazetteer ---------------------------------------------------------------

class Gazetteer:
    """
    - Hỗ trợ alias đa từ (ví dụ: 'Cty CP Sữa VN', 'Vietnam Dairy')
    - Exact alias: dùng regex hợp nhất, không O(n*m) vòng lặp
    - Ticker regex: lọc bằng canon_set
    - Fuzzy: chỉ chạy khi exact + ticker không đủ, và ưu tiên cụm >= 3 ký tự
    """
    def __init__(self, vn_path: Path, global_path: Path):
        self.vn: Dict[str, List[str]] = json.loads(Path(vn_path).read_text(encoding="utf-8"))
        self.gl: Dict[str, List[str]] = json.loads(Path(global_path).read_text(encoding="utf-8"))

        # alias → canonical (đã normalize không dấu, lower)
        alias2canon: Dict[str, str] = {}
        for canon, aliases in {**self.vn, **self.gl}.items():
            for a in aliases:
                alias2canon[lower_nodiac(a)] = canon
        self.alias2canon: Dict[str, str] = alias2canon
        self.canon_set: Set[str] = set(self.vn.keys()) | set(self.gl.keys())

        # Regex hợp nhất cho alias exact (ưu tiên alias dài để tránh “Viet” ăn “Viettel”)
        escaped = sorted(
            (re.escape(k) for k in self.alias2canon.keys()),
            key=len, reverse=True
        )
        # Dùng (?<!\w) & (?!\w) để chặn dính từ
        self.alias_union = re.compile(r"(?<!\w)(" + "|".join(escaped) + r")(?!\w)", re.I)

        # Danh sách alias phục vụ fuzzy
        self._alias_keys: List[str] = list(self.alias2canon.keys())

    def match_any(self, text: str) -> List[str]:
        td = lower_nodiac(text)
        found: Set[str] = set()

        # 1) Exact alias bằng regex union
        for m in self.alias_union.finditer(td):
            alias = m.group(1)
            canon = self.alias2canon.get(alias)
            if canon:
                found.add(canon)

        # 2) Ticker regex (lọc theo canon_set)
        if len(found) == 0:
            for tk in TICKER_RE.findall(text):
                if tk in self.canon_set:
                    found.add(tk)

        # 3) Fuzzy (chỉ khi vẫn ít kết quả). Lấy top-k để tránh nhiễu.
        if len(found) == 0:
            # Lấy các token/cụm >=3 ký tự (bao gồm cả multi-word ngắn)
            # tách đơn giản theo không chữ, sau đó lọc
            chunks = [c for c in re.split(r"\W+", td) if len(c) >= 3]
            # Đặt ngưỡng thấp hơn một chút (85) để bắt “shoppe” ~ “shopee”, nhưng vẫn tránh nhiễu
            # WRatio tốt cho khác biệt dài/ngắn; partial_ratio giữ alias con
            for ch in set(chunks):
                cand = process.extractOne(
                    ch, self._alias_keys,
                    scorer=fuzz.WRatio,
                    score_cutoff=85
                )
                if cand:
                    alias_key, score, _ = cand
                    found.add(self.alias2canon[alias_key])

        return list(found)

# --- Extractors ---------------------------------------------------------------

def extract_amount(text: str) -> Optional[dict]:
    """
    Trả về dict chuẩn hoá:
    {
      "raw": "...",
      "value": <float>,            # quy đổi theo unit (không áp dụng tỷ giá)
      "unit_multiplier": <int>,
      "currency": "VND"/"USD"/None
    }
    Nếu không khớp, trả về None.
    """
    m = AMOUNT_RE.search(text)
    if not m:
        return None

    raw = m.group(0).strip()
    num = _to_number(m.group("num"))
    unit = (m.group("unit") or "").lower()
    cur  = (m.group("cur") or m.group("prefix") or "").lower()

    mult = UNIT_ALIASES.get(unit, 1)
    currency = CURRENCY_ALIASES.get(cur, None)

    if num != num:  # NaN
        return None

    return {
        "raw": raw,
        "value": num * mult,
        "unit_multiplier": mult,
        "currency": currency,
    }

def extract_months(text: str) -> Optional[Tuple[int, Optional[int]]]:
    """
    Trả về (min_months, max_months|None).
    - "trong 3-6 tháng", "3 đến 6 tháng" -> (3, 6)
    - "sau 3 tháng", "khoảng 6 tháng", "3 tháng nữa" -> (3, None)
    - Không khớp -> None
    """
    m = MONTH_SPAN_RE.search(text)
    if not m:
        return None
    m1 = int(m.group("m1"))
    m2 = m.group("m2")
    return (m1, int(m2)) if m2 else (m1, None)
