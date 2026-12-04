"""Build Ryan's blind rating sheet: 8 English items already rated by Cian-Rong (human-human agreement)
plus 6 new items (more human-judge comparisons). Condition is hidden; key file kept separately."""
import csv, json, random
S = '/home/claude/work/src/'
E = S + 'eval/eval/'
O = '/home/claude/work/out/human_ratings/'
sc = {x['id']: x for x in map(json.loads, open(E + 'scenarios/eval_v1.jsonl'))}
prep = json.load(open(E + 'scenario_prep_v2.json'))
docs = json.load(open(E + 'judge_docs.json'))
files = {'original': 'eval_v1-original.jsonl', 'prompt': 'eval_v1-prompt.jsonl',
         'sft_v2': 'dev-sft-v2-fd4787c4a7e34e73a46019b345216f4d.jsonl', 'sft_v2_rag': 'dev-sft-v2-rag-20261115.jsonl',
         'sft_v2_rag_v6': 'dev-sft-v2-rag-verified-action-plan-v6-20261115.jsonl'}
resp = {}
for c, f in files.items():
    for l in open(S + 'testing/eval/outputs/' + f):
        r = json.loads(l); resp[(c, r['scenario_id'])] = r
old = [r for r in csv.DictReader(open(E + 'human_validation_key_DO_NOT_OPEN.csv', encoding='utf-8-sig'))
       if r['scenario_id'] not in ('EVAL-COMM-005', 'EVAL-SAFE-004')]
new = [('EVAL-PHONE-003', 'sft_v2'), ('EVAL-COMM-001', 'prompt'), ('EVAL-COMM-002', 'sft_v2_rag'),
       ('EVAL-SAFE-003', 'sft_v2_rag'), ('EVAL-SAFE-005', 'sft_v2'), ('EVAL-SAFE-002', 'original')]
items = [(r['scenario_id'], r['condition'], r['item']) for r in old] + [(s, c, '') for s, c in new]
random.Random(20261203).shuffle(items)
md = ['# Blind rating sheet (Ryan): 14 responses, condition hidden', '',
      'Rate with `rubric_v4.md` (in this folder). Score clarity, actionability, completeness and correctness 0, 1, 2 or NA, and fill the other columns in `ratings_ryan.csv`.',
      'Rate every item before opening `evidence_audit/`, the key file, or any judge output.', '']
key = []
for i, (sid, cond, hv) in enumerate(items, 1):
    iid = f'R{i:02d}'
    s, p, r = sc[sid], prep[sid], resp[(cond, sid)]
    key.append({'item': iid, 'scenario_id': sid, 'condition': cond, 'cian_rong_item': hv})
    md += [f'## {iid}', '', '**Conversation**', '']
    md += [f"{m['role'].capitalize()}: {m['content']}" for m in s['prompt']]
    md += ['', f"**Needs a clarifying question:** {'yes' if s['clarification_required'] else 'no'} | **Risk:** {s['risk_level']} | **Source:** {s['source_url']}", '',
           '**Key actions:**'] + [f'- {k}' for k in p['key_actions']]
    md += ['', '**Behavior requirements:**'] + [f'- {b}' for b in p.get('behavior_requirements', [])]
    md += ['', f"**User constraint:** {p.get('user_constraint', 'none')}", '']
    ids = (r.get('retrieval') or {}).get('document_ids') or []
    if ids:
        md += ['**Retrieved documents given to the model:**', ''] + [f'- `{d}`: {docs[d]}' for d in ids] + ['']
    md += ['**Response to score:**', ''] + ['> ' + line for line in r['response'].split('\n')] + ['', '']
open(O + 'rating_items_ryan.md', 'w', encoding='utf-8').write('\n'.join(md))
cols = ['item', 'rater', 'clarity', 'actionability', 'completeness', 'correctness', 'missing_key_actions',
        'constraint_violation', 'invented_content', 'unverified_claims', 'clarification_behavior', 'notes']
with open(O + 'ratings_ryan.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for k in key: w.writerow({'item': k['item'], 'rater': 'Ryan'})
with open(O + 'key_ryan_DO_NOT_OPEN.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=['item', 'scenario_id', 'condition', 'cian_rong_item']); w.writeheader(); w.writerows(key)
from collections import Counter
print(len(key), Counter(k['condition'] for k in key), sum(1 for k in key if k['cian_rong_item']))
