"""Verify the frozen Round 2 inputs against freeze_manifest.json (LF-normalized sha256) and that the set is approved."""
import json, hashlib, sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent / "round2"
m = json.load(open(root / "freeze_manifest.json", encoding="utf-8"))
assert m["approved"] is True, "round 2 is not approved"
ok = True
for name, v in m["files"].items():
    h = hashlib.sha256((root / v["path"]).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    print(("OK       " if h == v["sha256"] else "MISMATCH ") + name)
    ok &= (h == v["sha256"])
print("approved_by", m["approved_by"], m["approved_at"])
sys.exit(0 if ok else 1)
