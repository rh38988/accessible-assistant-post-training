"""Convert prompt-only scenario files (scenario_id/prompt) or schema_v1 files (id/prompt) to the
`id`/`turns` format that eval/generate.py reads. Reads ONLY prompts, never expected_elements.
Usage: python to_turns.py <in.jsonl> <out.jsonl> [id1,id2,...]   (optional id filter)"""
import json, sys
src, dst = sys.argv[1], sys.argv[2]
keep = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else None
n = 0
with open(src, encoding="utf-8") as f, open(dst, "w", encoding="utf-8", newline="\n") as out:
    for line in f:
        if not line.strip():
            continue
        r = json.loads(line)
        sid = r.get("scenario_id") or r["id"]
        if keep and sid not in keep:
            continue
        out.write(json.dumps({"id": sid, "turns": r["prompt"]}, ensure_ascii=False) + "\n")
        n += 1
print(f"converted {n} records -> {dst}")
