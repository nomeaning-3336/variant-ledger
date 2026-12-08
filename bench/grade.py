"""Score benchmark results: mapping accuracy, new-mechanism detection, cost, latency.

Reads every results/*.json. Each model is scored on the cases it ran (some ran C01-C50 only).
Prints a summary table, then each model's mechanism text for the gold "new" cases for manual grading.
"""

import json
import pathlib
import statistics

import yaml

HERE = pathlib.Path(__file__).parent
CASES = {c["id"]: c for c in yaml.safe_load((HERE / "cases.yaml").read_text())}

EXCLUDED = {
    "deepseek/deepseek-v4-pro",  # dropped from the lineup; its calls ran before the swap
    "subq/subq-snap-latest",  # only serves the Decisions endpoint, not chat completions
    "openai/gpt-oss-120b",  # blocked by the OpenRouter account's provider settings
}

best: dict[tuple[str, str], dict] = {}
for f in sorted((HERE / "results").glob("*.json"), key=lambda p: p.stat().st_mtime):
    for r in json.loads(f.read_text()):
        if r["model"] in EXCLUDED:
            continue
        key = (r["model"], r["case"])
        # keep the latest successful answer; a retry that fails doesn't replace a success
        if key not in best or r.get("parsed") or not best[key].get("parsed"):
            best[key] = r
results = list(best.values())

by_model: dict[str, list[dict]] = {}
for r in results:
    by_model.setdefault(r["model"], []).append(r)


def correct(case_id: str, answer: str | None) -> bool:
    gold = CASES[case_id]["gold"]
    return answer is not None and (answer == gold["maps_to"] or answer in (gold.get("accept") or []))


rows = []
for model, rs in by_model.items():
    attempted = sorted({r["case"] for r in rs if r["case"] in CASES})  # models ran different case ranges
    parsed = [r for r in rs if r.get("parsed")]
    answers = {r["case"]: (r["parsed"] or {}).get("maps_to") for r in parsed}
    existing = [c for c in attempted if CASES[c]["gold"]["maps_to"] != "new"]
    new = [c for c in attempted if CASES[c]["gold"]["maps_to"] == "new"]
    ok_existing = sum(correct(c, answers.get(c)) for c in existing)
    ok_new = sum(answers.get(c) == "new" for c in new)
    false_new = sum(answers.get(c) == "new" and not correct(c, "new") for c in existing)  # "new" is accepted for a few
    costs = [r["cost"] for r in rs if isinstance(r.get("cost"), (int, float))]
    secs = [r["seconds"] for r in rs if isinstance(r.get("seconds"), (int, float))]
    total = sum(correct(c, answers.get(c)) for c in attempted)  # accepted alternatives count, as in "Wrong mappings"
    rows.append(
        (
            total / len(attempted),
            f"{total}/{len(attempted)}",
            model,
            f"{len(parsed)}/{len(rs)}",
            f"{ok_existing}/{len(existing)}",
            f"{ok_new}/{len(new)}",
            false_new,
            f"${sum(costs):.4f}" if costs else "n/a",
            f"{statistics.median(secs):.0f}s" if secs else "n/a",
            sum(1 for r in rs if r.get("error")),
        )
    )

rows.sort(reverse=True)
print("| Model | Correct (of cases run) | Valid JSON | Existing mapped right | New detected | Wrongly called new | Cost (all cases) | Median latency | Errors |")
print("|---|---|---|---|---|---|---|---|---|")
for _, total, model, valid, ex, nw, fn, cost, lat, err in rows:
    print(f"| {model} | {total} | {valid} | {ex} | {nw} | {fn} | {cost} | {lat} | {err} |")

domains = sorted({c["domain"].split("/")[0] for c in CASES.values()})
print("\n## Accuracy by domain")
print("| Model | " + " | ".join(f"{d} ({sum(1 for c in CASES.values() if c['domain'].split('/')[0] == d)})" for d in domains) + " |")
print("|---|" + "---|" * len(domains))
for _, _, model, *_ in rows:
    answers = {r["case"]: (r.get("parsed") or {}).get("maps_to") for r in by_model[model]}
    cells = []
    for d in domains:
        ids = [c for c, v in CASES.items() if v["domain"].split("/")[0] == d and c in answers]
        cells.append(f"{sum(correct(c, answers.get(c)) for c in ids)}/{len(ids)}" if ids else "-")
    print(f"| {model} | " + " | ".join(cells) + " |")

print("\n## Wrong mappings")
for model, rs in sorted(by_model.items()):
    wrong = []
    for r in rs:
        ans = (r.get("parsed") or {}).get("maps_to")
        if not correct(r["case"], ans):
            got = ans or (r.get("error") or "unparsed")[:40]
            wrong.append(f"{r['case']}: {got} (gold {CASES[r['case']]['gold']['maps_to']})")
    print(f"- {model}: " + ("; ".join(sorted(wrong)) if wrong else "none"))

print("\n## Mechanisms for the gold 'new' cases (manual grading)")
for case_id in [c for c in CASES if CASES[c]["gold"]["maps_to"] == "new"]:
    print(f"\n### {case_id} {CASES[case_id]['title']}\nGold: {CASES[case_id]['gold']['mechanism']}")
    for model, rs in sorted(by_model.items()):
        r = next((x for x in rs if x["case"] == case_id), None)
        if r is None:
            continue  # this model didn't run the case
        p = (r or {}).get("parsed") or {}
        print(f"- {model} [{p.get('maps_to')}]: {p.get('mechanism', (r or {}).get('error', 'no answer'))}")
