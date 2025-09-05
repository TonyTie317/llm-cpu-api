import yaml, json
import regex as re
from pathlib import Path
from .normalizer import normalize, lower_nodiac
from .extractors import Gazetteer
from .router import level_from_intent

class Rulebase:
    def __init__(self, intents_path, rules_path, gaz_vn, gaz_gl):
        # Load YAML an toàn, fallback về list rỗng nếu file trống
        intents_loaded = yaml.safe_load(Path(intents_path).read_text(encoding="utf-8"))
        rules_loaded = yaml.safe_load(Path(rules_path).read_text(encoding="utf-8"))

        self.intents = intents_loaded if isinstance(intents_loaded, list) else (intents_loaded or [])
        self.rules = rules_loaded if isinstance(rules_loaded, list) else (rules_loaded or [])

        if isinstance(self.rules, list):
            self.rules.sort(key=lambda r: r.get("priority", 0), reverse=True)
        self.gaz = Gazetteer(gaz_vn, gaz_gl)

    def _contains_any(self, text, kws):
        td = lower_nodiac(text)
        return any(k.lower() in td for k in kws)

    def _regex(self, text, pattern):
        return re.search(pattern, text) is not None

    def _apply_extractors(self, text, extractor_list):
        out = {"companies": []}
        if not extractor_list:
            return out
        for ex in extractor_list:
            if ex == "gazetteer_company_any" or ex == "gazetteer_companies":
                out["companies"] = list(set(out["companies"]) | set(self.gaz.match_any(text)))
            elif ex == "ticker_regex":
                pass  # handled in gazetteer already
        return out

    def parse(self, text: str):
        text = normalize(text)
        # try each rule by priority
        for rule in self.rules:
            ok = True
            cond = rule.get("when", {})
            if "all" in cond:
                for c in cond["all"]:
                    if "contains_any" in c and not self._contains_any(text, c["contains_any"]):
                        ok = False; break
                    if "regex" in c and not self._regex(text, c["regex"]):
                        ok = False; break
            if "any" in cond and ok:
                subok = False
                for c in cond["any"]:
                    if "contains_any" in c and self._contains_any(text, c["contains_any"]):
                        subok = True; break
                    if "regex" in c and self._regex(text, c["regex"]):
                        subok = True; break
                ok = subok

            if not ok:
                continue

            # extract
            ex = self._apply_extractors(text, rule.get("extractors"))
            companies = ex.get("companies", [])

            # constraints
            cons = rule.get("constraints", {})
            if "min_companies" in cons and len(companies) < cons["min_companies"]:
                continue
            if "max_companies" in cons and len(companies) > cons["max_companies"]:
                # keep first N
                companies = companies[:cons["max_companies"]]

            # build output
            out = rule["output"].copy()
            if out.get("keyword_from") == "companies[0]":
                out["keyword"] = companies[0] if companies else None
                out.pop("keyword_from", None)
            elif out.get("keyword_from") == "companies[:]":
                out["keyword"] = companies
                out.pop("keyword_from", None)
            else:
                # if keyword is preset OR absent, leave as-is
                pass

            # fill level if missing
            out["level"] = out.get("level") or level_from_intent(out.get("intent"))

            # add meta
            out["meta"] = {
                "matched_rule": rule["name"],
                "companies_found": companies
            }
            return out

        # fallback
        return {
            "intent": "stock_analysis",
            "level": "ana-001",
            "keyword": None,
            "meta": {"matched_rule": "fallback"}
        }
