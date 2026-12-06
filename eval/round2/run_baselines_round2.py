"""Generate Round 2 baseline answers for the 12 frozen test questions.

Conditions:
    original : base model only (Qwen/Qwen2.5-3B-Instruct)
    prompt   : base model + the accessibility system prompt
               (eval/prompts/system_prompt.txt)

No training and no adapter are involved. Decoding is greedy, with the
same 768-token budget used by eval/generate.py for the dev13 runs.
Only role/content messages from each record's `prompt` enter the model;
the prompts-only file carries no evaluation metadata.

The input records are the frozen prompts-only scenarios:
    eval/round2/scenarios/eval_v2_prompts_only.jsonl
each line {"scenario_id": ..., "prompt": [{"role": ..., "content": ...}]}

Inspect the exact inputs without loading the model:
    python eval/round2/run_baselines_round2.py --condition prompt --out x.jsonl --dry-run

Generate (writes the answers plus a <out>.log.json log next to them):
    python eval/round2/run_baselines_round2.py --condition original --out eval/outputs/round2-original.jsonl
    python eval/round2/run_baselines_round2.py --condition prompt --out eval/outputs/round2-prompt.jsonl
"""
import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
DEFAULT_SCENARIOS = REPO / "eval/round2/scenarios/eval_v2_prompts_only.jsonl"
DEFAULT_SYSTEM_PROMPT = REPO / "eval/prompts/system_prompt.txt"
DEFAULT_MODEL = "Qwen/Qwen2.5-3B-Instruct"

CONDITIONS = {
    "original": dict(system=False),
    "prompt": dict(system=True),
}


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_jsonl(path):
    """Load prompts-only records, keeping participant/model input exactly as given."""
    scenarios, errors, seen_ids = [], [], set()
    with open(path, encoding="utf-8") as f:
        for line_no, line in enumerate(f, start=1):
            where = f"{path}:{line_no}"
            if not line.strip():
                errors.append(f"{where}: blank scenario line")
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append(f"{where}: invalid JSON ({exc})")
                continue
            if not isinstance(rec, dict) or set(rec) != {"scenario_id", "prompt"}:
                errors.append(f"{where}: record must have exactly 'scenario_id' and 'prompt'")
                continue
            sid = rec["scenario_id"]
            if not isinstance(sid, str) or not sid.strip():
                errors.append(f"{where}: scenario_id must be a non-empty string")
                continue
            if sid in seen_ids:
                errors.append(f"{where}: duplicate scenario_id '{sid}'")
            seen_ids.add(sid)
            prompt = rec["prompt"]
            if not isinstance(prompt, list) or not prompt:
                errors.append(f"{where}: prompt must be a non-empty list")
                continue
            for i, m in enumerate(prompt):
                if not isinstance(m, dict) or set(m) != {"role", "content"}:
                    errors.append(f"{where}: message {i} must have exactly 'role' and 'content'")
                elif m["role"] not in ("user", "assistant"):
                    errors.append(f"{where}: message {i} role must be 'user' or 'assistant'")
                elif not isinstance(m["content"], str) or not m["content"].strip():
                    errors.append(f"{where}: message {i} has empty content")
            if isinstance(prompt[-1], dict) and prompt[-1].get("role") != "user":
                errors.append(f"{where}: last message must be 'user'")
            scenarios.append(rec)
    if not scenarios:
        errors.append(f"{path}: no scenarios")
    if errors:
        raise ValueError("\n".join(errors))
    return scenarios


def build_messages(scenario, condition, system_prompt=""):
    messages = []
    if CONDITIONS[condition]["system"]:
        if not system_prompt.strip():
            raise ValueError("Accessibility system prompt must not be empty")
        messages.append({"role": "system", "content": system_prompt})
    messages.extend({"role": m["role"], "content": m["content"]} for m in scenario["prompt"])
    return messages


def build_all(args):
    cond = CONDITIONS[args.condition]
    system_prompt = (
        Path(args.system_prompt).read_text(encoding="utf-8").strip() if cond["system"] else ""
    )
    return [
        (sc["scenario_id"], build_messages(sc, args.condition, system_prompt))
        for sc in load_jsonl(args.scenarios)
    ]


def generation_kwargs(max_new_tokens):
    """One greedy decoding configuration shared by both conditions."""
    return {"max_new_tokens": max_new_tokens, "do_sample": False}


def response_record(scenario_id, condition, response):
    return {
        "scenario_id": scenario_id,
        "condition": condition,
        "adapter": None,
        "response": response,
    }


def parse_args(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--condition", choices=sorted(CONDITIONS), required=True)
    p.add_argument("--scenarios", default=str(DEFAULT_SCENARIOS))
    p.add_argument("--out", help="Response JSONL path (required unless --dry-run)")
    p.add_argument("--model", default=DEFAULT_MODEL)
    p.add_argument("--system-prompt", default=str(DEFAULT_SYSTEM_PROMPT))
    p.add_argument("--max-new-tokens", type=int, default=768)
    p.add_argument("--dry-run", action="store_true", help="Print the prompts and exit, no model loaded")
    args = p.parse_args(argv)
    if not args.out and not args.dry_run:
        p.error("--out is required unless --dry-run is set")
    if args.max_new_tokens <= 0:
        p.error("--max-new-tokens must be positive")
    return args


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    args = parse_args(argv)
    cond = CONDITIONS[args.condition]
    try:
        built = build_all(args)
    except (OSError, ValueError) as exc:
        raise SystemExit(str(exc)) from exc
    decoding = generation_kwargs(args.max_new_tokens)

    if args.dry_run:
        for scenario_id, messages in built:
            print(json.dumps({
                "scenario_id": scenario_id,
                "condition": args.condition,
                "adapter": None,
                "model": args.model,
                **decoding,
                "message_count": len(messages),
                "roles": [m["role"] for m in messages],
                "messages": messages,
            }, ensure_ascii=False))
        return

    started_utc = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    # Heavy imports only when actually generating.
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    use_bf16 = torch.cuda.is_available() and torch.cuda.is_bf16_supported()
    dtype = torch.bfloat16 if use_bf16 else torch.float32
    device = "cuda" if torch.cuda.is_available() else "cpu"
    tokenizer = AutoTokenizer.from_pretrained(args.model)
    model = AutoModelForCausalLM.from_pretrained(args.model, torch_dtype=dtype).to(device)
    model.eval()

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as out:
        for i, (scenario_id, messages) in enumerate(built, start=1):
            inputs = tokenizer.apply_chat_template(
                messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
            ).to(device)
            with torch.no_grad():
                output = model.generate(**inputs, **decoding)
            new_tokens = output[0][inputs["input_ids"].shape[1]:]
            response = tokenizer.decode(new_tokens, skip_special_tokens=True).strip()
            out.write(json.dumps(response_record(scenario_id, args.condition, response), ensure_ascii=False) + "\n")
            out.flush()
            print(f"[{i}/{len(built)}] {scenario_id} done")
    print(f"Wrote {args.out}")

    log = {
        "condition": args.condition,
        "model": args.model,
        "adapter": None,
        "decoding": {"do_sample": False, "max_new_tokens": args.max_new_tokens},
        "scenarios": str(args.scenarios),
        "scenarios_sha256": sha256_file(args.scenarios),
        "scenario_count": len(built),
        "scenario_ids": [sid for sid, _ in built],
        "system_prompt": str(args.system_prompt) if cond["system"] else None,
        "system_prompt_sha256": sha256_file(args.system_prompt) if cond["system"] else None,
        "generate_py": str(REPO / "eval/generate.py"),
        "generate_py_sha256": sha256_file(REPO / "eval/generate.py"),
        "runner": str(Path(__file__).resolve()),
        "runner_sha256": sha256_file(Path(__file__).resolve()),
        "output": str(out_path),
        "output_sha256": sha256_file(out_path),
        "output_lines": len(built),
        "started_utc": started_utc,
        "finished_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "device": device,
        "dtype": str(dtype),
    }
    log_path = Path(str(out_path) + ".log.json")
    log_path.write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {log_path}")


if __name__ == "__main__":
    main()
