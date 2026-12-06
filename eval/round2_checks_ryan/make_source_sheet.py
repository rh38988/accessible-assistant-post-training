#!/usr/bin/env python3
"""Make Ryan's source-verification sheet for evaluation scenarios.

One row per expected element (and one per key action, if a scenario_prep file is given), so each
reference step is checked against its official page. The columns to fill are empty; nothing is
pre-judged.

Usage:
  python make_source_sheet.py --scenarios eval_v2.jsonl [--prep scenario_prep_v3.json] --out source_check_round2.csv
"""
import argparse, csv, json


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenarios", required=True)
    ap.add_argument("--prep", help="scenario_prep json with key_actions per scenario (optional)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    prep = {}
    if a.prep:
        raw = json.load(open(a.prep, encoding="utf-8"))
        items = raw.items() if isinstance(raw, dict) else ((x.get("id") or x.get("scenario_id"), x) for x in raw)
        for sid, x in items:
            prep[sid] = x
    cols = ["scenario_id", "task", "device", "source_url", "access_date", "item_type", "item_no", "reference_text",
            "page_opens (Y/N)", "page_fits_device_and_version (Y/N/unclear)", "supported_by_page (Y/partial/N)",
            "page_quote_or_section", "problem (missing step / wrong label / outdated / not on page)", "checked_by", "checked_on"]
    rows = []
    for s in jl(a.scenarios):
        sid = s.get("id") or s.get("scenario_id")
        base = {"scenario_id": sid, "task": s.get("task", ""), "device": s.get("device", s.get("platform", "")),
                "source_url": s.get("source_url", ""), "access_date": s.get("access_date", "")}
        for i, e in enumerate(s.get("expected_elements") or [], 1):
            rows.append({**base, "item_type": "expected_element", "item_no": i, "reference_text": e})
        for i, k in enumerate((prep.get(sid) or {}).get("key_actions") or [], 1):
            rows.append({**base, "item_type": "key_action", "item_no": i,
                         "reference_text": k if isinstance(k, str) else json.dumps(k, ensure_ascii=False)})
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} rows -> {a.out}")


if __name__ == "__main__":
    main()
