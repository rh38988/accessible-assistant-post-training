"""Compute dataset statistics for the report (Table 1) from the packaged training files."""
import csv, json, hashlib, statistics, sys
from collections import Counter
from urllib.parse import urlparse

P = '/home/claude/work/out/Data/training/'

def jl(p): return [json.loads(l) for l in open(p, encoding='utf-8') if l.strip()]
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()

def v2_stats(path, index):
    rows = jl(path)
    idx = {r['id']: r for r in index}
    users = [sum(1 for m in r['messages'] if m['role'] == 'user') for r in rows]
    asst = [r['messages'][-1]['content'] for r in rows]
    words = [len(a.split()) for a in asst]
    chars = [sum(len(m['content']) for m in r['messages']) for r in rows]
    urls = Counter(); doms = Counter()
    for r in rows:
        for s in r.get('sources') or []:
            u = s.get('url') if isinstance(s, dict) else s
            if u:
                urls[u] += 1; doms[urlparse(u).netloc.replace('www.', '')] += 1
    return dict(
        n=len(rows), sha=sha(path),
        scenario=Counter(idx[r['id']]['scenario'] for r in rows),
        category=Counter(r['category'] for r in rows),
        sensitive=sum(1 for r in rows if str(r.get('sensitive')).lower() == 'true'),
        multiturn=sum(1 for u in users if u > 1),
        tasks=len({r['task_id'] for r in rows}),
        task_types=len({idx[r['id']]['task_type'] for r in rows}),
        pages=len(urls), domains=doms.most_common(8),
        platform=Counter(r['platform'] for r in rows).most_common(8),
        reviewed=sum(1 for r in rows if str(r.get('reviewed')).lower() == 'true'),
        origin=Counter(idx[r['id']]['origin'] for r in rows),
        ai_decision=Counter(idx[r['id']]['ai_decision'] for r in rows),
        revised=sum(1 for r in rows if idx[r['id']]['text_revised'] == 'True'),
        rounds=Counter(idx[r['id']]['review_rounds'] for r in rows),
        words_median=statistics.median(words), words_mean=round(statistics.mean(words), 1), words_max=max(words),
        chars_max=max(chars),
    )

def g_stats(path):
    rows = jl(path)
    words = [len(r['messages'][-1]['content'].split()) for r in rows]
    return dict(n=len(rows), sha=sha(path), words_median=statistics.median(words),
                words_mean=round(statistics.mean(words), 1), words_max=max(words),
                keys=sorted(rows[0].keys()))

index = list(csv.DictReader(open(P + 'v2/train_v2_index.csv', encoding='utf-8')))
out = {}
for name in ['v2.0', 'v2.1', 'v2.2']:
    out[name] = v2_stats(P + f'v2/train_v2_en.{name}.jsonl', index)
res = jl(P + 'v2/train_v2_reserve.jsonl')
out['reserve'] = dict(n=len(res), sha=sha(P + 'v2/train_v2_reserve.jsonl'))
out['grounded'] = g_stats(P + 'grounded_sft_500/grounded_sft_500.jsonl')
out['index_status'] = Counter(r['final_status'] for r in index)
json.dump(out, open('/home/claude/work/out/Data/training/stats/dataset_stats.json', 'w'), indent=1, default=str)
for k, v in out.items(): print(k, v if not isinstance(v, dict) else {a: b for a, b in v.items()})
