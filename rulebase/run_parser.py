import sys, json
from pathlib import Path
from engine.parser import Rulebase

ROOT = Path(__file__).parent

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_parser.py \"<user query>\"")
        sys.exit(1)

    text = sys.argv[1]
    rb = Rulebase(
        intents_path=ROOT/"configs/intents.yaml",
        rules_path=ROOT/"configs/rules.yaml",
        gaz_vn=ROOT/"data/gazetteer_vn.json",
        gaz_gl=ROOT/"data/gazetteer_global.json"
    )
    out = rb.parse(text)
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
