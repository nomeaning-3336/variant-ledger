"""Snap + Particle routing on the 100-case benchmark, compared with Particle alone.

Uses saved answers: results/snap.json (SubQ Snap 1.3 on the Decisions API, every case) and Particle-1's
answers from results/*.json (the run.py prompt, every case). Each policy combines those same answers, so
differences between policies come from routing alone.

  A     Snap decides. When it says "new", Particle writes the entry. (Snap's decision is final.)
  A+    Like A, but Particle may overrule a "new" call by mapping the bug to an existing entry.
  B@t   Snap's match to an existing entry stands only when its confidence is at least t; Particle decides
        everything else, existing or new.
  C     Particle alone.
  Oracle  Right whenever either model was right: the ceiling for any router over these two models.

Usage: python combo.py [stage-2 model]   # default particle-ai/particle-1; writes results/combo.md
       python combo.py subq/subq-savant-1.4   # same policies with Savant as stage 2; writes results/combo_savant.md
"""

import collections
import json
import pathlib
import statistics
import sys

import yaml

HERE = pathlib.Path(__file__).parent
CASES = {c["id"]: c for c in yaml.safe_load((HERE / "cases.yaml").read_text())}
PARTICLE = sys.argv[1] if len(sys.argv) > 1 else "particle-ai/particle-1"  # the stage-2 model
NAME = {"particle-ai/particle-1": "Particle", "subq/subq-savant-1.4": "Savant"}.get(PARTICLE, PARTICLE)
NEW = "new"
THRESHOLDS = [0.5, 0.7, 0.8, 0.85, 0.9, 0.95]
HALVES = {
    "C01-C50 (threshold 0.85 was picked on these)": [c for c in CASES if int(c[1:]) <= 50],
    "C51-C100 (held out)": [c for c in CASES if int(c[1:]) > 50],
}


def load_particle() -> dict[str, dict]:
    best: dict[str, dict] = {}
    for f in sorted((HERE / "results").glob("*.json"), key=lambda p: p.stat().st_mtime):
        for r in json.loads(f.read_text()):
            if r["model"] == PARTICLE and (r["case"] not in best or r.get("parsed") or not best[r["case"]].get("parsed")):
                best[r["case"]] = r
    return best


SNAP = {r["case"]: r for r in json.loads((HERE / "results" / "snap.json").read_text())}
PART = load_particle()
assert all((SNAP.get(c) or {}).get("parsed") for c in CASES), "Snap must have answered every case"
MISSING = [c for c in CASES if not (PART.get(c) or {}).get("parsed")]  # scored as wrong


def s_choice(c: str) -> str:
    return SNAP[c]["parsed"]["maps_to"]


def s_conf(c: str) -> float:
    return SNAP[c]["parsed"].get("confidence") or 0.0


def p_choice(c: str) -> str | None:
    return ((PART.get(c) or {}).get("parsed") or {}).get("maps_to")


def correct(c: str, ans: str | None) -> bool:
    g = CASES[c]["gold"]
    return ans is not None and (ans == g["maps_to"] or ans in (g.get("accept") or []))


def gold_new(c: str) -> bool:
    return CASES[c]["gold"]["maps_to"] == NEW


# Each policy maps a case id to (final answer, whether Particle was called).
def policy_a(c):
    return s_choice(c), s_choice(c) == NEW


def policy_a_plus(c):
    return (s_choice(c), False) if s_choice(c) != NEW else (p_choice(c), True)


def policy_b(t):
    def run(c):
        if s_choice(c) != NEW and s_conf(c) >= t:
            return s_choice(c), False
        return p_choice(c), True
    return run


def policy_c(c):
    return p_choice(c), True


def oracle(c):
    for ans in (s_choice(c), p_choice(c)):
        if correct(c, ans):
            return ans, True
    return p_choice(c), True


POLICIES = [("A: Snap decides, Particle writes", policy_a), ("A+: Particle may overrule Snap's \"new\"", policy_a_plus)]
POLICIES += [(f"B@{t}: Snap's match stands at confidence >= {t}", policy_b(t)) for t in THRESHOLDS]
POLICIES += [("C: Particle alone", policy_c), ("Oracle (either model right)", oracle)]


def score(policy, ids: list[str]) -> dict:
    out = collections.Counter()
    cost = secs = 0.0
    for c in ids:
        final, used = policy(c)
        ok = correct(c, final)
        out["correct"] += ok
        out["existing_ok" if not gold_new(c) else "new_ok"] += ok
        if not ok:
            if final == NEW:
                out["duplicate"] += 1  # an entry the registry already has gets written again
            elif gold_new(c):
                out["lost"] += 1  # a new mechanism is filed under an entry that doesn't describe it
            else:
                out["misfiled"] += 1
        if policy is not policy_c:
            secs += SNAP[c].get("seconds") or 0
        if used and policy is not oracle:
            out["particle_calls"] += 1
            cost += (PART.get(c) or {}).get("cost") or 0
            secs += (PART.get(c) or {}).get("seconds") or 0
    return collections.Counter({**out, "n": len(ids), "existing_n": sum(not gold_new(c) for c in ids),
            "new_n": sum(gold_new(c) for c in ids), "cost": cost, "secs": secs})


def table(ids: list[str]) -> list[str]:
    rows = ["| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Particle calls | Particle cost | Model time |",
            "|---|---|---|---|---|---|---|---|---|---|"]
    for name, pol in POLICIES:
        s = score(pol, ids)
        cost = "n/a" if pol is oracle else f"${s['cost']:.4f}"
        calls = "n/a" if pol is oracle else f"{s['particle_calls']}/{s['n']}"
        secs = "n/a" if pol is oracle else f"{s['secs']:.0f}s"
        rows.append(f"| {name} | {s['correct']}/{s['n']} | {s['existing_ok']}/{s['existing_n']} | {s['new_ok']}/{s['new_n']} "
                    f"| {s['duplicate']} | {s['lost']} | {s['misfiled']} | {calls} | {cost} | {secs} |")
    return rows


lines = ["# Snap + Particle vs Particle alone (100 cases)", ""]
lines += ["Cost counts Particle only: SubQ lists Snap 1.3 as free. Model time adds up each call's latency "
          "(Snap's calls take a fraction of a second; Particle's take several seconds).", ""]
if NAME == "Savant":
    lines += ["Savant's cost is at SubQ's list price ($0.10 input, $0.50 output per 1M tokens, reasoning billed as output); "
              "SubQ lists it as free while it is in preview.", ""]
if MISSING:
    lines += [f"Particle gave no usable answer for {', '.join(MISSING)}; those count as wrong.", ""]
lines += ["## All 100 cases", ""] + table(list(CASES)) + [""]
for label, ids in HALVES.items():
    lines += [f"## {label}", ""] + table(ids) + [""]

# Snap's calibration: how often its choice is right at each confidence level.
lines += ["## Snap's confidence vs accuracy", "",
          "| Snap's confidence | Existing-entry calls (right) | \"New\" calls (right) | Held-out existing-entry calls (right) |",
          "|---|---|---|---|"]
edges = [0, 0.5, 0.7, 0.85, 0.95, 1.01]
for lo, hi in zip(edges, edges[1:]):
    ids = [c for c in CASES if lo <= s_conf(c) < hi]
    ex = [c for c in ids if s_choice(c) != NEW]
    nw = [c for c in ids if s_choice(c) == NEW]
    held = [c for c in ex if int(c[1:]) > 50]
    lines.append(f"| {lo:.2f} to {min(hi, 1):.2f} | {len(ex)} ({sum(correct(c, s_choice(c)) for c in ex)}) "
                 f"| {len(nw)} ({sum(correct(c, s_choice(c)) for c in nw)}) "
                 f"| {len(held)} ({sum(correct(c, s_choice(c)) for c in held)}) |")
lines.append("")

# How well each model separates "already in the registry" from "new".
lines += ["## Telling known from new", "", "| Model | Calls \"new\" | Of those, right | Gold-new cases caught | Known bugs called new |", "|---|---|---|---|---|"]
for name, pick in (("Snap", s_choice), ("Particle", p_choice)):
    calls = [c for c in CASES if pick(c) == NEW]
    lines.append(f"| {name} | {len(calls)} | {sum(correct(c, NEW) for c in calls)} | "
                 f"{sum(pick(c) == NEW for c in CASES if gold_new(c))}/{sum(map(gold_new, CASES))} | "
                 f"{sum(pick(c) == NEW and not correct(c, NEW) for c in CASES)} |")
lines.append("")

# Snap run-to-run: the first 50 cases were also classified in an earlier run.
prev_path = HERE / "results" / "archive" / "snap_C01-C50_run1.json"
if prev_path.exists():
    prev = {r["case"]: r["parsed"] for r in json.loads(prev_path.read_text()) if r.get("parsed")}
    same = [c for c in prev if prev[c]["maps_to"] == s_choice(c)]
    diffs = [abs((prev[c]["confidence"] or 0) - s_conf(c)) for c in prev]
    lines += ["## Snap run to run (C01-C50 classified twice)", "",
              f"- Same choice in {len(same)}/{len(prev)} cases; median confidence change {statistics.median(diffs):.3f}, largest {max(diffs):.3f}."]
    for c in prev:
        if prev[c]["maps_to"] != s_choice(c):
            lines.append(f"- {c}: {prev[c]['maps_to']}@{prev[c]['confidence']:.2f} then {s_choice(c)}@{s_conf(c):.2f} (gold {CASES[c]['gold']['maps_to']})")
    lines.append("")

# Accuracy by domain for the main policies.
domains = sorted({c["domain"].split("/")[0] for c in CASES.values()})
main = [("A", policy_a), ("B@0.85", policy_b(0.85)), ("C", policy_c)]
lines += ["## Accuracy by domain", "", "| Domain | Cases | " + " | ".join(n for n, _ in main) + " |", "|---|---|" + "---|" * len(main)]
for d in domains:
    ids = [c for c, v in CASES.items() if v["domain"].split("/")[0] == d]
    lines.append(f"| {d} | {len(ids)} | " + " | ".join(str(sum(correct(c, p(c)[0]) for c in ids)) for _, p in main) + " |")
lines.append("")

# Every case where at least one model was wrong.
lines += ["## Cases at least one model got wrong", "", "| Case | Bug | Gold | Snap | Particle |", "|---|---|---|---|---|"]
for c in CASES:
    if not (correct(c, s_choice(c)) and correct(c, p_choice(c))):
        g = CASES[c]["gold"]
        gold = g["maps_to"] + (f" (also {', '.join(g['accept'])})" if g.get("accept") else "")
        sm = "" if correct(c, s_choice(c)) else " ✗"
        pm = "" if correct(c, p_choice(c)) else " ✗"
        lines.append(f"| {c} | {CASES[c]['title']} | {gold} | {s_choice(c)} @{s_conf(c):.2f}{sm} | {p_choice(c)}{pm} |")
lines.append("")

# What policy A would add to the registry: Particle's entry for every case Snap called new.
lines += ["## Entries policy A would add (Particle's write-up for each case Snap called new)", ""]
for c in CASES:
    if s_choice(c) == NEW:
        p = (PART.get(c) or {}).get("parsed") or {}
        tag = "new mechanism" if correct(c, NEW) else f"DUPLICATE of {CASES[c]['gold']['maps_to']}"
        lines.append(f"- {c} [{tag}] **{p.get('name')}**: {' '.join(str(p.get('mechanism', '')).split())}")
lines.append("")

report = "\n".join(lines).replace("Particle", NAME)
(HERE / "results" / ("combo.md" if NAME == "Particle" else f"combo_{NAME.lower()}.md")).write_text(report)
print(report)
