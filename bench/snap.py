"""SubQ Snap as the stage-1 router: does a finding map to an existing registry entry, or is it new?

Uses the Decisions endpoint (POST /v1/systemone) with one choice question whose options are the registry
entries plus "new". The API key is injected by the environment's network proxy.

Usage: python snap.py            # classify every benchmark case, write results/snap.json
"""

import json
import pathlib
import time
import urllib.request

import yaml

HERE = pathlib.Path(__file__).parent
SNAP_MODEL = "subq-snap-1.3"
NEW_OPTION = "new"


def criteria_for(registry: list[dict]) -> dict[str, str]:
    crit = {e["id"]: f"{e['name']}. {' '.join(e['mechanism'].split())}" for e in registry}
    crit[NEW_OPTION] = "None of the entries above describes the bug's root mechanism; it needs a new entry."
    return crit


def classify(text: str, registry: list[dict], retries: int = 3) -> dict:
    """Return {"choice", "confidence", "p_new", "top3", "seconds"} or {"error"}."""
    body = {
        "model": SNAP_MODEL,
        "state": " ".join(text.split()),
        "questions": {
            "mechanism": {
                "type": "choice",
                "instructions": (
                    "Which registry entry describes this security bug's root mechanism? "
                    "Judge the underlying mechanism, not the product or domain."
                ),
                "criteria": criteria_for(registry),
            }
        },
    }
    req = urllib.request.Request(
        "https://api.subq.ai/v1/systemone",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "Authorization": "Bearer proxy-injected"},
    )
    for attempt in range(retries):
        start = time.time()
        try:
            resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
        except Exception as e:  # noqa: BLE001
            if attempt == retries - 1:
                return {"error": repr(e)[:200]}
            time.sleep(2 * (attempt + 1))
            continue
        ans = resp["answers"]["mechanism"]
        probs = ans["probabilities"]
        top3 = sorted(probs.items(), key=lambda kv: -kv[1])[:3]
        return {
            "choice": ans["choice"],
            "confidence": ans.get("confidence"),
            "p_new": probs.get(NEW_OPTION),
            "top3": [[k, round(v, 3)] for k, v in top3],
            "seconds": round(time.time() - start, 2),
            "input_tokens": resp.get("usage", {}).get("input_tokens"),
        }
    return {"error": "unreachable"}


def main() -> None:
    registry = yaml.safe_load((HERE.parent / "tools" / "base_registry.yaml").read_text())
    cases = yaml.safe_load((HERE / "cases.yaml").read_text())
    rows = []
    for c in cases:
        r = classify(c["writeup"], registry)
        row = {"model": "subq/snap-1.3 (decisions)", "case": c["id"], "seconds": r.get("seconds"), "cost": 0.0}
        if "error" in r:
            row["error"] = r["error"]
        else:
            row["parsed"] = {"maps_to": r["choice"], "confidence": r["confidence"], "p_new": r["p_new"], "top3": r["top3"]}
        rows.append(row)
        print(c["id"], r.get("choice", r.get("error")), r.get("confidence"), r.get("top3"))
    (HERE / "results" / "snap.json").write_text(json.dumps(rows, indent=2))


if __name__ == "__main__":
    main()
