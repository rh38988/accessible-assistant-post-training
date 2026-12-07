"""Judge reliability and human agreement. Usage: python agreement.py <repo_root> <out_dir>"""
import csv, json, sys, collections
import numpy as np
repo, out = sys.argv[1], sys.argv[2]
E = repo + "/eval/"
DIMS = ["clarity", "actionability", "completeness", "correctness"]

def rd(p):
    with open(p, encoding="utf-8") as f: return list(csv.DictReader(f))

def num(x):
    x = (x or "").strip()
    return None if x in ("", "NA") else int(x)

def qwk(a, b):
    """quadratic weighted kappa on 0..2; None if undefined"""
    a, b = np.array(a), np.array(b)
    if len(a) < 2: return None
    k = 3
    O = np.zeros((k, k))
    for i, j in zip(a, b): O[i, j] += 1
    ha, hb = O.sum(1), O.sum(0)
    Ex = np.outer(ha, hb) / O.sum()
    W = np.array([[(i - j) ** 2 for j in range(k)] for i in range(k)]) / (k - 1) ** 2
    den = (W * Ex).sum()
    if den == 0: return None
    return 1 - (W * O).sum() / den

def stats(pairs):
    pairs = [(x, y) for x, y in pairs if x is not None and y is not None]
    n = len(pairs)
    if n == 0: return dict(n=0, exact=None, within1=None, kappa=None)
    a = [p[0] for p in pairs]; b = [p[1] for p in pairs]
    k = qwk(a, b)
    return dict(n=n, exact=sum(x == y for x, y in pairs) / n,
                within1=sum(abs(x - y) <= 1 for x, y in pairs) / n,
                kappa=None if k is None else round(k, 2))

# judge: blind_id -> run -> scores
key = {r["blind_id"]: (r["scenario_id"], r["condition"]) for r in rd(E + "judge_out_v4/key_condition_DO_NOT_SHOW_JUDGE.csv")}
sc2bid = {v: k for k, v in key.items()}
J = collections.defaultdict(dict)
for line in open(E + "judge_out_v4/judge_raw.jsonl", encoding="utf-8"):
    r = json.loads(line)
    if r["parsed"]: J[r["blind_id"]][r["run"]] = {d: (None if r["parsed"]["scores"][d] in ("NA", None) else int(r["parsed"]["scores"][d])) for d in DIMS}

res = {}
# 1. judge run1 vs run2 (all items)
res["judge_run1_vs_run2"] = {d: stats([(J[b].get(1, {}).get(d), J[b].get(2, {}).get(d)) for b in J if 1 in J[b] and 2 in J[b]]) for d in DIMS}

# human tables
ryan = {r["item"]: r for r in rd(E + "human_validation_ryan/ratings_ryan.csv")}
rkey = {r["item"]: r for r in rd(E + "human_validation_ryan/key_ryan.csv")}
cian = {r["item"]: r for r in rd(E + "human_validation_ratings.csv")}

def rscore(it, d): return num(ryan[it][d])
def cscore(h, d):
    row = cian[h]
    if d == "actionability": return num(row["actionability_v4"]) if row["actionability_v4"].strip() else None
    return num(row[d])

shared = [(it, rkey[it]["cian_rong_item"]) for it in rkey if rkey[it]["cian_rong_item"] and rkey[it]["cian_rong_item"] in cian]
# 2. human vs human (8 shared)
hh = {}
for d in DIMS:
    hh[d] = stats([(rscore(it, d), cscore(h, d)) for it, h in shared])
res["human_vs_human_shared8"] = hh
res["human_vs_human_note"] = "Cian-Rong: clarity/correctness/completeness rated with v2, actionability = actionability_v4 column. Completeness mapping differs between v2 and v4 (not strictly comparable)."

# 3. Ryan vs judge (14), judge run1, run2, and mean-rounded not used
def jget(it, d, run):
    b = sc2bid.get((rkey[it]["scenario_id"], rkey[it]["condition"]))
    return None if b is None else J[b].get(run, {}).get(d)
res["ryan_vs_judge_14"] = {f"run{run}": {d: stats([(rscore(it, d), jget(it, d, run)) for it in rkey]) for d in DIMS} for run in (1, 2)}

# 4. Cian vs judge (8 shared items)
res["cian_vs_judge_8"] = {f"run{run}": {d: stats([(cscore(h, d), jget(it, d, run)) for it, h in shared]) for d in DIMS} for run in (1, 2)}

# 5. item table
rows = []
for it, h in shared:
    for d in DIMS:
        rows.append(dict(item=it, cian_item=h, dim=d, ryan=rscore(it, d), cian=cscore(h, d), judge1=jget(it, d, 1), judge2=jget(it, d, 2)))
for it in rkey:
    if not rkey[it]["cian_rong_item"]:
        for d in DIMS:
            rows.append(dict(item=it, cian_item="", dim=d, ryan=rscore(it, d), cian=None, judge1=jget(it, d, 1), judge2=jget(it, d, 2)))
with open(out + "/item_scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(res, open(out + "/agreement_results.json", "w"), indent=1)

def fmt(s):
    if s["n"] == 0: return "n=0"
    return f"n={s['n']}, exact={s['exact']:.2f}, within1={s['within1']:.2f}, kappa={s['kappa']}"
for sec in ["judge_run1_vs_run2", "human_vs_human_shared8"]:
    print(sec)
    for d in DIMS: print("  ", d, fmt(res[sec][d]))
for sec in ["ryan_vs_judge_14", "cian_vs_judge_8"]:
    for run in ("run1", "run2"):
        print(sec, run)
        for d in DIMS: print("  ", d, fmt(res[sec][run][d]))
