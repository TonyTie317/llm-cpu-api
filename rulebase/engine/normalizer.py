import regex as re
import unicodedata

def normalize(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "")
    t = re.sub(r"\s+", " ", t.strip())
    return t

def lower_nodiac(text: str) -> str:
    t = normalize(text).lower()
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    return t
