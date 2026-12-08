"""Benchmark open-weight models on extracting registry entries from bug write-ups, via OpenRouter.

The API key is injected by the environment's network proxy; the Authorization header below is a
placeholder that the proxy replaces. Only public, already-fixed bugs are sent (cases.yaml).

Usage: python run.py [--models m1,m2] [--cases C01,C02]
"""

import argparse
import concurrent.futures as cf
import json
import pathlib
import random
import time
import urllib.request

import yaml

HERE = pathlib.Path(__file__).parent
REGISTRY = yaml.safe_load((HERE.parent / "tools" / "base_registry.yaml").read_text())
CASES = yaml.safe_load((HERE / "cases.yaml").read_text())
OUT = HERE / "results"

DEFAULT_MODELS = [
    "tencent/hy4-flash",
    "deepseek/deepseek-v4.1-flash",
    "qwen/qwen4-35b-a3b",
    "z-ai/glm-5.3-flash",
    "openai/gpt-oss-120b",
    "thinkingmachines/inkling-2-small",
    "deepseek/deepseek-v4.1-flash-1017",
    "subq/subq-snap-latest",
    "subq/subq-savant-1.4",
]

# The index sent to models: names and mechanisms only. Instances are left out on purpose, because some
# reference findings that are not public yet.
INDEX = "\n".join(f"- {e['id']}: {e['name']}. {' '.join(e['mechanism'].split())}" for e in REGISTRY)

SYSTEM = """You turn security bug write-ups into entries for a registry of reusable vulnerability mechanisms.
A mechanism is target-independent: it must describe what goes wrong in terms that would let someone find
the same kind of bug in a completely different product. Never copy product-specific details into the
mechanism, preconditions or check steps. Use only facts stated in the write-up.

Existing registry entries:
{index}

If an existing entry captures the bug's root mechanism, map to it. Otherwise answer "new".

Reply with one JSON object and nothing else:
{{
  "maps_to": "<existing id or new>",
  "name": "<short mechanism name>",
  "mechanism": "<1-3 sentences, target-independent>",
  "preconditions": ["<what a target must have for this to apply>", "..."],
  "attacker": "<what the attacker must control>",
  "check": ["<step to test a new target for this mechanism>", "..."],
  "proof": "<what a convincing proof of concept looks like, including a control>",
  "confidence": <0.0-1.0>
}}"""


SUBQ_PRICE_PER_M = {"subq-savant-1.4": (0.10, 0.50)}  # (input, output) USD per 1M tokens, SubQ list price (free in preview)
MAX_TOKENS = None  # --max-tokens; Savant counts its reasoning as output, so 8,000 can run out before the answer


def endpoint(model: str) -> tuple[str, str, bool]:
    """Return (url, api model id, is_openrouter). Models named subq/<id> go to SubQ directly.

    A suffix such as subq/subq-savant-1.4@max sets SubQ's reasoning_effort and keeps the results apart."""
    model = model.split("@", 1)[0]
    if model.startswith("subq/"):
        return "https://api.subq.ai/v1/chat/completions", model.split("/", 1)[1], False
    return "https://openrouter.ai/api/v1/chat/completions", model, True


def call(model: str, case: dict) -> dict:
    url, api_model, is_openrouter = endpoint(model)
    body = {
        "model": api_model,
        "messages": [
            {"role": "system", "content": SYSTEM.format(index=INDEX)},
            {"role": "user", "content": f"Write-up:\n{' '.join(case['writeup'].split())}"},
        ],
        "temperature": 0.2 if is_openrouter else 1,  # SubQ only accepts temperature 1
        "max_tokens": MAX_TOKENS or (4000 if is_openrouter else 8000),
    }
    if is_openrouter:
        body["usage"] = {"include": True}
    if "@" in model:
        body["reasoning_effort"] = model.split("@", 1)[1]  # SubQ: low, high (default) or max
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer sk-or-v1-placeholder-replaced-by-proxy",
            "X-Title": "vulnreg-bench",
        },
    )
    for attempt in range(8):  # rate limits (429) and server errors are retried with backoff
        start = time.time()
        try:
            with urllib.request.urlopen(req, timeout=1800) as resp:
                data = json.loads(resp.read())
            break
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}: {e.read()[:300]!r}"
            if e.code not in (429, 500, 502, 503, 504) or attempt == 7:
                return {"model": model, "case": case["id"], "error": err}
        except Exception as e:  # noqa: BLE001
            return {"model": model, "case": case["id"], "error": repr(e)}
        time.sleep(min(300, 5 * 2 ** attempt) * (0.5 + random.random()))
    elapsed = time.time() - start
    text = (data.get("choices") or [{}])[0].get("message", {}).get("content") or ""
    parsed = None
    try:
        start_i, end_i = text.index("{"), text.rindex("}") + 1
        parsed = json.loads(text[start_i:end_i])
    except ValueError:
        pass
    usage = data.get("usage", {})
    cost = usage.get("cost")
    if cost is None and api_model in SUBQ_PRICE_PER_M and usage.get("prompt_tokens") is not None:
        pin, pout = SUBQ_PRICE_PER_M[api_model]
        cost = (usage["prompt_tokens"] * pin + (usage.get("completion_tokens") or 0) * pout) / 1e6
    return {
        "model": model,
        "case": case["id"],
        "seconds": round(elapsed, 1),
        "prompt_tokens": usage.get("prompt_tokens"),
        "completion_tokens": usage.get("completion_tokens"),
        "cost": cost,
        "parsed": parsed,
        "raw": text if parsed is None else None,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", default=",".join(DEFAULT_MODELS))
    ap.add_argument("--cases", default="")
    ap.add_argument("--out", default="results.json", help="file name inside results/")
    ap.add_argument("--workers", type=int, default=8, help="concurrent requests (lower it for rate-limited models)")
    ap.add_argument("--max-tokens", type=int, default=None, help="output cap, reasoning included (default 4000 OpenRouter, 8000 SubQ)")
    args = ap.parse_args()
    global MAX_TOKENS
    MAX_TOKENS = args.max_tokens
    models = [m for m in args.models.split(",") if m]
    cases = [c for c in CASES if not args.cases or c["id"] in args.cases.split(",")]
    OUT.mkdir(exist_ok=True)
    jobs = [(m, c) for m in models for c in cases]
    results = []
    with cf.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for r in pool.map(lambda mc: call(*mc), jobs):
            results.append(r)
            status = r.get("error") or (r["parsed"] or {}).get("maps_to", "UNPARSED")
            print(f"{r['model']:32s} {r['case']}  {status}  {r.get('seconds', '')}s  ${r.get('cost')}")
    (OUT / args.out).write_text(json.dumps(results, indent=2))
    total = sum(r.get("cost") or 0 for r in results)
    print(f"\n{len(results)} calls, total cost ${total:.4f}")


if __name__ == "__main__":
    main()
