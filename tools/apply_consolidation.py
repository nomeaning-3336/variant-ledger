"""Apply a consolidation report to the ledger: fold each duplicate group into the entry it says to keep, apply
the re-parentings, and rebuild counts from the log.

tools/consolidate.py reads the whole registry in one Savant request and only reports; this is the step that
changes the registry, so it writes every change to ledger/merges.jsonl and refuses anything it cannot apply
safely: unknown ids, a group whose keep is not a member, a re-parenting that would make a cycle.

Entries created after the report was made are left alone, but anything that pointed at a folded entry (a parent
link, an advisory's final entry) is repointed at the entry that was kept.

Usage: python -I -X utf8 -u tools/apply_consolidation.py --corpus-cache D:/Downloads/sav-work/corpus.json [--push] [--dry-run]
"""

import argparse
import datetime as dt
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # python -I doesn't put the script's folder on the path
import import_inbox  # noqa: E402

ingest = import_inbox.ingest


def resolve(remap: dict[str, str], i: str) -> str:
    seen = set()
    while i in remap and i not in seen:
        seen.add(i)
        i = remap[i]
    return i


def plan(led, report: dict) -> tuple[list[dict], list[dict], list[str]]:
    """What would change: the groups that can be folded, the re-parentings that can be applied, and what was
    refused and why."""
    by_id = {e["id"]: e for e in led.entries}
    remap, groups, refused = {}, [], []
    for g in report.get("duplicates") or []:
        ids = [i for i in dict.fromkeys(g.get("ids") or []) if i in by_id]
        keep = g.get("keep")
        if len(ids) < 2:
            refused.append(f"group {g.get('ids')}: fewer than two entries still in the registry")
            continue
        if keep not in ids:
            refused.append(f"group {ids}: keep {keep!r} is not one of its entries")
            continue
        folded = [i for i in ids if i != keep]
        for i in folded:
            remap[i] = keep
        groups.append({"keep": keep, "folded": folded, "why": str(g.get("why") or "")})
    # a keep that another group folds away: follow the chain to the entry that survives
    for g in groups:
        g["keep"] = resolve(remap, g["keep"])
    groups = [g for g in groups if g["folded"]]

    parents = {e["id"]: e.get("parent") for e in led.entries}
    reparent = []
    for r in report.get("reparent") or []:
        i, p = r.get("id"), r.get("parent")
        if i not in by_id or p not in by_id or i == p:
            refused.append(f"re-parenting {i} -> {p}: unknown id")
            continue
        p = resolve(remap, p)
        if parents.get(i) == p:
            continue
        x, seen = p, set()
        while x and x not in seen:
            seen.add(x)
            x = parents.get(x)
        if i in seen:
            refused.append(f"re-parenting {i} -> {p}: would make a cycle")
            continue
        parents[i] = p
        reparent.append({"id": i, "parent": p, "why": str(r.get("why") or "")})
    return groups, reparent, refused


def apply_plan(led, groups: list[dict], reparent: list[dict]) -> None:
    remap = {i: g["keep"] for g in groups for i in g["folded"]}
    for e in led.entries:
        if e.get("parent") in remap:
            e["parent"] = remap[e["parent"]]
        if e["id"] in remap:  # the kept entry learns every CWE its folded twins carried
            e["cwes"] = sorted(set(e.get("cwes") or []) | {c for i in remap if remap[i] == e["id"]
                                                           for c in (led.by_id[i].get("cwes") or [])})
    for r in led.records:
        if r.get("final") in remap:
            r["final"] = remap[r["final"]]
    for r in reparent:
        led.by_id[r["id"]]["parent"] = r["parent"]
    led.entries = [e for e in led.entries if e["id"] not in remap]
    led.by_id = {e["id"]: e for e in led.entries}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--report", help="consolidation.json (default: next to the registry)")
    ap.add_argument("--corpus", help="comma-separated advisory folders, as ingest.py takes")
    ap.add_argument("--corpus-cache", help="corpus.json written by tools/sav_batches.py")
    ap.add_argument("--push", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="report what would change and exit")
    args = ap.parse_args()
    if not args.corpus and not args.corpus_cache:
        ap.error("one of --corpus or --corpus-cache is needed")

    led = ingest.Ledger(pathlib.Path(args.ledger))
    report = json.loads((pathlib.Path(args.report) if args.report else led.path / "consolidation.json")
                        .read_text(encoding="utf-8"))
    groups, reparent, refused = plan(led, report)
    folded = sum(len(g["folded"]) for g in groups)
    print(f"report of {report.get('when')} over {report.get('entries'):,} entries; the registry now has "
          f"{len(led.entries):,}: {len(groups)} groups to fold ({folded} entries retired), "
          f"{len(reparent)} re-parentings, {len(refused)} refused", flush=True)
    for g in groups:
        print(f"  keep {g['keep']} <- {', '.join(g['folded'])}" + (f"  ({g['why']})" if g["why"] else ""), flush=True)
    for r in reparent:
        print(f"  {r['id']} now under {r['parent']}" + (f"  ({r['why']})" if r["why"] else ""), flush=True)
    for why in refused:
        print(f"  refused: {why}", flush=True)
    if args.dry_run or not (groups or reparent):
        return

    apply_plan(led, groups, reparent)
    import_inbox.rebuild_counts(led)
    import_inbox.save(led)
    with open(led.path / "merges.jsonl", "a", encoding="utf-8") as f:
        when = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        for g in groups:
            f.write(json.dumps({"at": when, "round": led.round, "kept": g["keep"], "folded": g["folded"],
                                "why": g["why"], "source": "consolidation"}, ensure_ascii=False) + "\n")
        for r in reparent:
            f.write(json.dumps({"at": when, "round": led.round, "id": r["id"], "parent": r["parent"],
                                "why": r["why"], "source": "consolidation"}, ensure_ascii=False) + "\n")
    total = len(import_inbox.load_corpus(args))
    import_inbox.write_progress(led, total, f"Consolidated: {folded} entries folded into {len(groups)} and "
                                            f"{len(reparent)} re-parented after a whole-registry check.")
    decided = len({r["ghsa"] for r in led.records if r["stage"] != "error"})
    print(f"done: {len(led.entries):,} entries, {decided:,} of {total:,} advisories decided; "
          f"{folded} retired, {len(reparent)} re-parented", flush=True)
    if args.push:
        ingest.push(led, led.round, "main")


if __name__ == "__main__":
    main()
