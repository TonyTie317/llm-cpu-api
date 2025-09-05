# Map intent → level (backup nếu cần)
INTENT_TO_LEVEL = {
    "stock_analysis": "ana-001",
    "stock_compare": "comp-001",
    "pe_valuation": "pe-001",
    "tradingagent_compare": "comp-002-ta-via",
    "investment_simulation": "sil-001-3",
    "query_toplist": "qry-10",
    "out_of_scope": "sorry-001"
}

def level_from_intent(intent: str) -> str:
    return INTENT_TO_LEVEL.get(intent, "ana-001")
