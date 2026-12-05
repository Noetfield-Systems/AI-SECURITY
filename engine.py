"""Bounded local policy scope evaluator. Not a trusted authorization decision."""
import json
import sys
from pathlib import Path

def analyze(data):
    g=data["grant"]; r=data["request"]; now=data["now"]
    if type(now) is not int or type(g["expires_at"]) is not int or not isinstance(g["actions"],list) or not isinstance(data["seen_nonces"],list):
        raise ValueError("invalid policy inputs")
    for obj, fields in ((g,("subject","audience","resource")),(r,("subject","audience","resource","action","nonce"))):
        if any(not isinstance(obj[k],str) or not obj[k] for k in fields):
            raise ValueError("explicit scope required")
    if any(not isinstance(a,str) or not a for a in g["actions"]+data["seen_nonces"]):
        raise ValueError("nonempty actions and nonces required")
    reasons=[]
    for k in ("subject","audience","resource"):
        if g[k]!=r[k]: reasons.append(k+"_mismatch")
    if r["action"] not in g["actions"]: reasons.append("action_not_granted")
    if now>=g["expires_at"]: reasons.append("expired")
    if r["nonce"] in data["seen_nonces"]: reasons.append("replay")
    return {"policy_candidate":"deny" if reasons else "scope_matches","reasons":reasons,"signature_verified":False,"authorized":False,"scope":"local fixture only; trusted identity and durable nonce reservation required"}

if __name__ == "__main__":
    if len(sys.argv)!=2: raise SystemExit("usage: python engine.py input.json")
    print(json.dumps(analyze(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))),indent=2,sort_keys=True))
