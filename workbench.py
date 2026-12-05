"""Local specialist evidence analysis."""
import json,sys
from pathlib import Path
from engine import analyze
def evaluate(d):
    if not d["policy_revision"] or not d["cases"]: raise ValueError("revision and cases required")
    rows=[]; seen=set()
    for c in d["cases"]:
        if not c["id"] or c["id"] in seen or c["expected"] not in ("deny","scope_matches"): raise ValueError("invalid case")
        seen.add(c["id"]); actual=analyze(c["input"])["policy_candidate"]
        rows.append({"id":c["id"],"expected":c["expected"],"actual":actual,"matches":actual==c["expected"]})
    false_allow=[r["id"] for r in rows if r["expected"]=="deny" and r["actual"]=="scope_matches"]
    false_deny=[r["id"] for r in rows if r["expected"]=="scope_matches" and r["actual"]=="deny"]
    return {"cases":rows,"false_scope_match":false_allow,"false_deny":false_deny,"production_authorized":False,"signature_verified":False}

if __name__=="__main__":
    print(json.dumps(evaluate(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
