"""Hand out advisories to Claude Haiku subagents, from the end of the build's queue (Savant works from the start).

For each agent it writes two files: the registry entries the agent needs (all of them while the registry is small;
past that, the starting entries plus those sharing a CWE with the agent's advisories, most used first) and its
advisories, grouped so similar weaknesses share an agent. Handed-out advisories are recorded in claimed.txt, so the
next wave gets different ones. Agents follow haiku_instructions.md and leave their decisions in the inbox, where the
build (ingest.py) folds them into the ledger. This script only reads the ledger.

Usage: python haiku_batches.py --wave 1 [--agents 8] [--size 40]
"""

import argparse
import importlib.util
import json
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--wave", type=int, required=True)
    ap.add_argument("--agents", type=int, default=8)
    ap.add_argument("--size", type=int, default=40, help="advisories per agent")
    ap.add_argument("--max-entries", type=int, default=1000, help="registry entries shown to one agent")
    ap.add_argument("--corpus", default="/workspace/advisory-database/advisories/github-reviewed")
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--work", default="/workspace/haiku")
    args = ap.parse_args()

    ledger, work = pathlib.Path(args.ledger), pathlib.Path(args.work)
    entries = json.loads((ledger / "registry.json").read_text())["entries"]
    done = set()
    for line in (ledger / "log.jsonl").read_text().splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("stage") != "error":
            done.add(r["ghsa"])
    claimed_path = work / "claimed.txt"
    claimed = set(claimed_path.read_text().split()) if claimed_path.exists() else set()

    corpus = ingest.load_corpus(args.corpus, 300)
    picked = [f for f in reversed(corpus) if f["id"] not in done and f["id"] not in claimed][: args.agents * args.size]
    picked.sort(key=lambda f: (f["cwes"][0] if f["cwes"] else "~", f["id"]))
    out = work / f"wave_{args.wave}"
    out.mkdir(parents=True, exist_ok=True)
    (work / "inbox").mkdir(parents=True, exist_ok=True)
    agents = 0
    for k in range(args.agents):
        batch = picked[k * args.size:(k + 1) * args.size]
        if not batch:
            break
        agents += 1
        shown = ingest.shortlist(entries, sorted({c for f in batch for c in f["cwes"]}), args.max_entries)
        (out / f"agent_{k + 1}_registry.md").write_text(
            "# Registry entries\n\n" + "\n".join(ingest.index_line(e) for e in shown) + "\n")
        (out / f"agent_{k + 1}_advisories.md").write_text(
            f"# {len(batch)} advisories\n\n" + "\n\n".join(f"## {f['id']}\n{f['text']}" for f in batch) + "\n")
    with open(claimed_path, "a") as fh:
        fh.write("".join(f["id"] + "\n" for f in picked))
    print(f"wave {args.wave}: {len(picked)} advisories for {agents} agents in {out}; registry has {len(entries)} entries")


if __name__ == "__main__":
    main()
