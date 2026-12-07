"""Paired per-scenario comparison (candidate - baseline) from judge_out_v4.
Usage: python paired_comparison.py <repo_root> <out_dir> [baseline candidate]
Per-scenario score = mean of the 2 judge runs (NA excluded). Overall = mean of valid dimension means.
Bootstrap: 2000 resamples of scenarios, seed 20261205, percentile 95% CI."""
import csv, json, sys, collections
import numpy as np
repo, out = sys.argv[1], sys.argv[2]
base, cand = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else ("prompt", "sft_v2")
E = repo + "/eval/judge_out_v4/"
DIMS = ["clarity", "actionability", "completeness", "correctness"]
key = {r["blind_id"]: (r["scenario_id"], r["condition"]) for r in csv.DictReader(open(E + "key_condition_DO_NOT_SHOW_JUDGE.csv", encoding="utf-8"))}
S = collections.defaultdict(lambda: collections.defaultdict(list))  # (scn,cond)->dim->[scores]
for line in open(E + "judge_raw.jsonl", encoding="utf-8"):
    r = json.loads(line)
    if not r["parsed"]: continue
    for d in DIMS:
        v = r["parsed"]["scores"][d]
        if v not in ("NA", None): S[key[r["blind_id"]]][d].append(int(v))
scns = sorted({k[0] for k in S})
def m(scn, cond, d):
    v = S[(scn, cond)].get(d, [])
    return float(np.mean(v)) if v else None
def overall(scn, cond):
    vs = [m(scn, cond, d) for d in DIMS]; vs = [x for x in vs if x is not None]
    return float(np.mean(vs)) if vs else None
rng = np.random.default_rng(20261205)
def boot(diffs):
    a = np.array(diffs); n = len(a)
    bs = [a[rng.integers(0, n, n)].mean() for _ in range(2000)]
    return float(a.mean()), float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
rows = []
res = {}
for d in DIMS + ["overall"]:
    diffs, ids = [], []
    for s in scns:
        b = overall(s, base) if d == "overall" else m(s, base, d)
        c = overall(s, cand) if d == "overall" else m(s, cand, d)
        if b is None or c is None: continue
        diffs.append(c - b); ids.append(s)
        rows.append(dict(dim=d, scenario=s, baseline=round(b, 2), candidate=round(c, 2), diff=round(c - b, 2)))
    mean, lo, hi = boot(diffs)
    res[d] = dict(n_pairs=len(diffs), mean_diff=round(mean, 2), ci_lo=round(lo, 2), ci_hi=round(hi, 2),
                  better=sum(x > 1e-9 for x in diffs), worse=sum(x < -1e-9 for x in diffs), tie=sum(abs(x) <= 1e-9 for x in diffs),
                  baseline_mean=round(float(np.mean([r["baseline"] for r in rows if r["dim"] == d])), 2),
                  candidate_mean=round(float(np.mean([r["candidate"] for r in rows if r["dim"] == d])), 2))
json.dump(dict(baseline=base, candidate=cand, results=res), open(out + f"/paired_{cand}_vs_{base}.json", "w"), indent=1)
with open(out + f"/paired_{cand}_vs_{base}_items.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(f"{cand} - {base}")
for d, r in res.items():
    print(f"{d:14s} n={r['n_pairs']:2d} base={r['baseline_mean']:.2f} cand={r['candidate_mean']:.2f} diff={r['mean_diff']:+.2f} [{r['ci_lo']:+.2f},{r['ci_hi']:+.2f}] better/worse/tie={r['better']}/{r['worse']}/{r['tie']}")
print("\nper-scenario overall:")
for r in rows:
    if r["dim"] == "overall": print(r["scenario"], r["baseline"], r["candidate"], f"{r['diff']:+.2f}")
