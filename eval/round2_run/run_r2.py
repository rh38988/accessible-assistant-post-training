"""Thin wrapper around eval/generate.py. Adds ONE condition, `original` (base model, no system prompt,
no retrieval, no adapter). Everything else (greedy decoding, max_new_tokens=768, chat template,
Qwen/Qwen2.5-3B-Instruct) is the unmodified generate.py. Usage identical to generate.py:
    python eval/round2_run/run_r2.py --condition original --scenarios X --out Y
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))  # eval/
import generate as g
g.CONDITIONS["original"] = dict(system=False, fewshot=False, rag=False, adapter=False)
g.main()
