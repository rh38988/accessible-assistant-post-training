"""Reproduction check: do fresh outputs equal the Dev13 reference outputs (greedy decoding)?
Usage: python compare_dev13.py <fresh.jsonl> <dev13_ref.jsonl>"""
import json, sys
load = lambda p: {json.loads(l)["scenario_id"]: json.loads(l)["response"] for l in open(p, encoding="utf-8") if l.strip()}
fresh, ref = load(sys.argv[1]), load(sys.argv[2])
same = diff = 0
for sid, resp in fresh.items():
    if sid not in ref:
        print("NOT IN REF", sid); continue
    ok = resp.strip() == ref[sid].strip()
    same += ok; diff += (not ok)
    print(("IDENTICAL " if ok else "DIFFERENT ") + sid)
    if not ok:
        n = next((i for i, (a, b) in enumerate(zip(resp, ref[sid])) if a != b), min(len(resp), len(ref[sid])))
        print(f"   first difference at char {n}; fresh={resp[max(0,n-30):n+60]!r}; ref={ref[sid][max(0,n-30):n+60]!r}")
print(f"RESULT: {same} identical, {diff} different")
sys.exit(0 if diff == 0 else 1)
