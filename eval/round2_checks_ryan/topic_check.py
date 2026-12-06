#!/usr/bin/env python3
"""Topic-level overlap check: evaluation scenarios vs training task groups.

check_overlap.py compares wording and exact source URLs. This script adds a topic check, because a
test question can share a task with training data without sharing any wording. For every scenario it
reports:
  - same official page: the scenario's source_url matches a training source after removing the
    locale (en-us, en-tj ...) and the query string;
  - the 3 nearest training topics by TF-IDF cosine similarity of (task name + user turns + page titles),
    for the grounded task groups and for the v2 tasks separately.
A flag means "a person should read this pair", not "this is an overlap".

Usage:
  python topic_check.py --scenarios eval_v2.jsonl \
      --v2 train_v2_en.v2.1.jsonl train_v2_en.v2.2.jsonl train_v2_reserve.jsonl --v2-index train_v2_index.csv \
      --grounded grounded_sft_500.jsonl --out-md topic_check_round2.md --out-csv topic_check_round2.csv
"""
import argparse, csv, json, math, re
from collections import Counter, defaultdict
from urllib.parse import urlparse

STOP = set("""a an the and or but if to of in on for with at by from as is are was were be been it its this that
these those i me my you your we our they them he she his her do does did how what why when where which who can
could would should will just so not no yes up out about into over then than there here have has had get got go
please want need like also some any all one two help am im ive dont cant wont""".split())
LOCALE = re.compile(r"^[a-z]{2}(-[a-z]{2,4})?$")
SLUG_STOP = {"and", "the", "a", "an", "to", "of", "your"}
DROP_PARAMS = {"hl", "lang", "locale", "ref", "visit_id", "p"}


def jl(p):
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def norm_url(u):
    if not u:
        return ""
    p = urlparse(u.strip().lower())
    host = p.netloc.replace("www.", "")
    parts = [s for s in p.path.split("/") if s and not LOCALE.match(s)]
    # The same article can live under slugs that differ only by small words
    # (FTC: how-spot-avoid-report-... vs how-spot-avoid-and-report-...).
    parts = ["-".join(w for w in seg.split("-") if w not in SLUG_STOP) for seg in parts]
    q = sorted(kv for kv in p.query.split("&") if kv and kv.split("=")[0] not in DROP_PARAMS
               and not kv.startswith("utm_"))
    return host + "/" + "/".join(parts).rstrip("/") + ("?" + "&".join(q) if q else "")


def tokens(t):
    return [w for w in re.findall(r"[a-z0-9]+", str(t).lower()) if w not in STOP and len(w) > 1]


def user_text(messages):
    return " ".join(m["content"] for m in messages if m.get("role") == "user")


def src_urls(rec):
    out = []
    for s in rec.get("sources") or []:
        out.append(s.get("url") if isinstance(s, dict) else s)
    return [u for u in out if u]


def src_titles(rec):
    return " ".join(s.get("title", "") for s in rec.get("sources") or [] if isinstance(s, dict))


def build_topics(records, key):
    docs, urls = defaultdict(list), defaultdict(set)
    for r in records:
        k = key(r)
        docs[k].append(str(k).replace("_", " ") + " " + user_text(r["messages"]) + " " + src_titles(r))
        for u in src_urls(r):
            urls[k].add(norm_url(u))
    return {k: " ".join(v) for k, v in docs.items()}, urls


class Tfidf:
    def __init__(self, docs):
        self.keys = list(docs)
        tf = [Counter(tokens(docs[k])) for k in self.keys]
        df = Counter(w for c in tf for w in c)
        n = len(tf)
        self.idf = {w: math.log((1 + n) / (1 + d)) + 1 for w, d in df.items()}
        self.vecs = [self._vec(c) for c in tf]

    def _vec(self, c):
        v = {w: (1 + math.log(f)) * self.idf.get(w, 0) for w, f in c.items()}
        nrm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / nrm for w, x in v.items()}

    def top(self, text, k=3):
        q = self._vec(Counter(tokens(text)))
        sims = [(sum(q.get(w, 0) * x for w, x in v.items()), key) for key, v in zip(self.keys, self.vecs)]
        return sorted(sims, reverse=True)[:k]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scenarios", required=True)
    ap.add_argument("--v2", nargs="*", default=[])
    ap.add_argument("--v2-index", help="train_v2_index.csv, to name v2 topics by task type")
    ap.add_argument("--grounded", nargs="*", default=[])
    ap.add_argument("--flag", type=float, default=0.25, help="similarity at or above this is flagged for reading (0.25 flags the topics the evaluation owner judged related on dev13)")
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--out-csv", required=True)
    a = ap.parse_args()

    scen = jl(a.scenarios)
    ttype = {}
    if a.v2_index:
        for r in csv.DictReader(open(a.v2_index, encoding="utf-8-sig")):
            ttype[r["id"]] = r["task_type"]
    v2 = [r for p in a.v2 for r in jl(p)]
    gr = [r for p in a.grounded for r in jl(p)]
    sets = []
    if v2:
        d, u = build_topics(v2, lambda r: ttype.get(r["id"], r.get("task_id", "?")))
        sets.append(("v2", Tfidf(d), u))
    if gr:
        d, u = build_topics(gr, lambda r: r.get("task_group", r.get("task_id", "?")))
        sets.append(("grounded", Tfidf(d), u))

    rows, md = [], []
    md.append(f"# Topic check: {a.scenarios}\n")
    md.append(f"Training topics: " + ", ".join(f"{n} {len(t.keys)}" for n, t, _ in sets) +
              f". Flag threshold: similarity >= {a.flag}, or the same official page.\n")
    md.append("| Scenario | Task | Same page in | Nearest v2 topics | Nearest grounded groups | Flag |")
    md.append("|---|---|---|---|---|---|")
    for s in scen:
        sid = s.get("id") or s.get("scenario_id")
        text = f"{s.get('task', '')} {user_text(s['prompt']) if isinstance(s.get('prompt'), list) else s.get('prompt', '')}"
        su = norm_url(s.get("source_url", ""))
        cells, flag = {}, []
        for name, tf, urls in sets:
            top = tf.top(text)
            same = sorted(k for k, us in urls.items() if su and su in us)
            cells[name] = "; ".join(f"{k} {sim:.2f}" for sim, k in top)
            cells[name + "_same"] = same
            if same:
                flag.append(f"same page ({name}: {', '.join(same)})")
            if top and top[0][0] >= a.flag:
                flag.append(f"similar {name} topic ({top[0][1]} {top[0][0]:.2f})")
            rows.append({"scenario": sid, "task": s.get("task", ""), "set": name, "same_page": "|".join(same),
                         **{f"top{i+1}": f"{k}" for i, (sim, k) in enumerate(top)},
                         **{f"sim{i+1}": f"{sim:.3f}" for i, (sim, k) in enumerate(top)}})
        same_all = "; ".join(f"{n}: {', '.join(cells[n + '_same'])}" for n, _, _ in sets if cells[n + "_same"]) or "none"
        md.append(f"| {sid} | {s.get('task', '')} | {same_all} | {cells.get('v2', '')} | {cells.get('grounded', '')} | "
                  f"{'READ: ' + '; '.join(flag) if flag else 'no'} |")
    md.append("\nA flag asks a person to read the scenario next to the training examples of that topic and decide: "
              "same task (overlap), related task (note it), or different task. Similarity uses words only, so "
              "it can miss a paraphrased task and can flag unrelated tasks that share device words.")
    open(a.out_md, "w", encoding="utf-8").write("\n".join(md) + "\n")
    with open(a.out_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=sorted({k for r in rows for k in r}, key=lambda x: (x not in ("scenario", "task", "set", "same_page"), x)))
        w.writeheader(); w.writerows(rows)
    print(f"{len(scen)} scenarios -> {a.out_md}")


if __name__ == "__main__":
    main()
