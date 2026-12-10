"""Benchmark models from the user's own subscriptions (Codex CLI, Claude Code CLI) on the 100 cases.

Runs the cases in batches with tools/sub_worker.py, the same prompt and output format the production inbox workers
use, against the 24 starting entries. Saves results/sub_<model>.json in run.py's format, so grade.py scores them
next to Savant and the others. No API keys and no OpenRouter: see tools/sub_worker.py.

Usage: python sub_bench.py --models codex:gpt-6.2-sol@high,codex:gpt-6.1-terra@high,claude:claude-haiku-5-5
                           [--batch 25] [--workers 4]
"""

import argparse
import concurrent.futures as cf
import json
import pathlib
import re
import sys
import time

import yaml

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "tools"))
import sub_worker  # noqa: E402

REGISTRY = yaml.safe_load((HERE.parent / "tools" / "base_registry.yaml").read_text(encoding="utf-8"))
CASES = yaml.safe_load((HERE / "cases.yaml").read_text(encoding="utf-8"))
INDEX = [f"- {e['id']}: {e['name']}. {' '.join(e['mechanism'].split())}" for e in REGISTRY]


def run_batch(spec: str, batch: list[dict]) -> list[dict]:
    items = [(c["id"], "Write-up:\n" + " ".join(c["writeup"].split())) for c in batch]
    try:
        out = sub_worker.call(spec, sub_worker.build_prompt(INDEX, items))
    except Exception as e:  # noqa: BLE001
        return [{"model": spec, "case": c["id"], "error": str(e)[:300]} for c in batch]
    by_id = {str(d.get("ghsa")): d for d in out["decisions"] if isinstance(d, dict)}
    rows = []
    for c in batch:
        d = by_id.get(c["id"])
        if d is None:
            rows.append({"model": spec, "case": c["id"], "error": "no decision for this case"})
            continue
        maps_to = {"existing": d.get("id"), "new": "new"}.get(d.get("decision"), "unclear")
        entry = d.get("entry") or {}
        rows.append({"model": spec, "case": c["id"], "seconds": round(out["seconds"] / len(batch), 1),
                     "batch_seconds": out["seconds"], "cost": None,
                     "parsed": {"maps_to": maps_to, "name": entry.get("name"), "mechanism": entry.get("mechanism"),
                                "parent": entry.get("parent"), "same_as": d.get("same_as"),
                                "confidence": d.get("confidence")}})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", required=True)
    ap.add_argument("--batch", type=int, default=25)
    ap.add_argument("--workers", type=int, default=4, help="CLI calls at once, across all models")
    ap.add_argument("--cases", default="", help="comma-separated case ids (default: all)")
    args = ap.parse_args()
    specs = [m for m in args.models.split(",") if m]
    cases = [c for c in CASES if not args.cases or c["id"] in args.cases.split(",")]
    jobs = [(s, cases[i:i + args.batch]) for s in specs for i in range(0, len(cases), args.batch)]
    print(f"{len(jobs)} batches: {len(specs)} models x {len(cases)} cases in batches of {args.batch}", flush=True)
    results: dict[str, list[dict]] = {s: [] for s in specs}
    t0 = time.time()
    with cf.ThreadPoolExecutor(args.workers) as pool:
        futs = {pool.submit(run_batch, s, b): (s, b) for s, b in jobs}
        for f in cf.as_completed(futs):
            s, b = futs[f]
            rows = f.result()
            results[s] += rows
            errs = [r["error"] for r in rows if "error" in r]
            took = next((r["batch_seconds"] for r in rows if "batch_seconds" in r), None)
            print(f"[{time.time() - t0:6.0f}s] {s} {b[0]['id']}-{b[-1]['id']}: "
                  + (f"ERROR {errs[0][:160]}" if errs else f"ok in {took:.0f}s"), flush=True)
    for s, rows in results.items():
        name = re.sub(r"[^A-Za-z0-9.\-]+", "_", s)
        (HERE / "results" / f"sub_{name}.json").write_text(json.dumps(rows, indent=1), encoding="utf-8")
    print("saved; score with: python grade.py", flush=True)


if __name__ == "__main__":
    main()
