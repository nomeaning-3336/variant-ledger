"""Import decisions from the build's inbox into the ledger, in rounds of a few hundred advisories.

tools/ingest.py imports the inbox at the start of its next round, but it then needs SubQ for the round itself.
This does the same import on its own: it reads the inbox files in chunks and folds each chunk in as one round
(tools/ingest.py's import_inbox does the checking, and merges new entries of that round that describe the same
mechanism, which needs a working SubQ key: see _ensure_subq_key). Counts and examples are rebuilt from the log
afterwards.

Entries written in different rounds can still describe the same mechanism; tools/consolidate.py finds those
across the whole registry and tools/apply_consolidation.py folds them in.

Nothing is pushed unless --push is given.

Usage: python -I -X utf8 -u tools/import_inbox.py --inbox D:/Downloads/inbox \
           --corpus-cache D:/Downloads/sav-work/corpus.json [--chunk 20] [--push] [--dry-run]
"""

import argparse
import collections
import importlib.util
import json
import os
import pathlib
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent


def _ensure_subq_key() -> None:
    """ingest.py reads SUBQ_API_KEY when it is imported and otherwise sends a placeholder, so its merge calls
    fail with 401 and merge_groups quietly keeps every candidate apart. Give it the key pi's subq provider is
    signed in with, the same one tools/sub_worker.py uses. It only ever goes into a request header."""
    if os.environ.get("SUBQ_API_KEY"):
        return
    try:
        key = json.loads((pathlib.Path.home() / ".pi" / "agent" / "auth.json").read_text(encoding="utf-8"))["subq"]["key"]
    except (OSError, ValueError, KeyError, TypeError):
        return
    os.environ["SUBQ_API_KEY"] = key


_ensure_subq_key()
_spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ingest)


def load_corpus(args) -> list[dict]:
    if args.corpus_cache:
        return json.loads(pathlib.Path(args.corpus_cache).read_text(encoding="utf-8"))
    return ingest.load_corpus(args.corpus, 300)


def chunk_files(files: list[pathlib.Path], size: int) -> list[list[pathlib.Path]]:
    """Groups of `size` files; a file is never split. Each group becomes one round, and a round costs one
    Savant call to merge its new entries, so groups are kept large."""
    return [files[i:i + size] for i in range(0, len(files), size)]


def rebuild_counts(led) -> None:
    """Counts and examples come from the log, so they stay right after entries are folded together."""
    for e in led.entries:
        e["count"], e["examples"] = 0, []
    for r in led.records:
        e = led.by_id.get(r.get("final"))
        if e is not None:
            e["count"] += 1
            if len(e["examples"]) < 5:
                e["examples"].append(r["ghsa"])


def save(led) -> None:
    tmp = led.path / "registry.json.tmp"
    tmp.write_text(json.dumps({"round": led.round, "entries": led.entries}, ensure_ascii=False, indent=1))
    os.replace(tmp, led.path / "registry.json")
    tmp = led.path / "log.jsonl.tmp"
    tmp.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in led.records), encoding="utf-8")
    os.replace(tmp, led.path / "log.jsonl")


def write_progress(led, total: int, note: str) -> None:
    """ingest.py's progress page, with its --until line replaced by how this ledger is actually being built."""
    args = argparse.Namespace(skip_at=0.85, switch_at=0.30, audit=0.10, until="", push_every=0, branch="main")
    ingest.write_progress(led, ingest.window_stats(led, args), total, ingest.now(), len(led.done_ids()), args, note)
    p = led.path / "progress.md"
    lines = p.read_text(encoding="utf-8").splitlines()
    lines = [("- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py"
              if line.startswith("- Stops at") else line) for line in lines]
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--inbox", required=True)
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--corpus", help="comma-separated advisory folders, as ingest.py takes")
    ap.add_argument("--corpus-cache", help="corpus.json written by tools/sav_batches.py")
    ap.add_argument("--chunk", type=int, default=20, help="inbox files per round (each file is one batch of 20)")
    ap.add_argument("--push", action="store_true", help="commit and push the ledger when done")
    ap.add_argument("--dry-run", action="store_true", help="report what would be imported and exit")
    args = ap.parse_args()
    if not args.corpus and not args.corpus_cache:
        ap.error("one of --corpus or --corpus-cache is needed")

    led = ingest.Ledger(pathlib.Path(args.ledger))
    corpus = load_corpus(args)
    by_id = {f["id"]: f for f in corpus}
    inbox = pathlib.Path(args.inbox)
    files = sorted(inbox.glob("*.json"))
    done = led.done_ids()
    usable, skipped = [], collections.Counter()
    for f in files:
        try:
            ds = json.loads(f.read_text(encoding="utf-8"))["decisions"]
        except (OSError, ValueError, KeyError, TypeError):
            skipped["unreadable"] += 1
            continue
        new = [d for d in ds if isinstance(d, dict) and d.get("ghsa") in by_id and d["ghsa"] not in done]
        if not new:
            skipped["already in the ledger"] += 1
        else:
            usable.append(f)
    chunks = chunk_files(usable, args.chunk)
    print(f"{len(files)} inbox files, {len(usable)} to import in {len(chunks)} rounds "
          f"({dict(skipped) or 'nothing skipped'}); ledger at round {led.round}, {len(led.entries)} entries",
          flush=True)
    if args.dry_run:
        return
    if (led.path / "STOP").exists():
        sys.exit("ledger/STOP exists; not importing")

    before = {e["id"] for e in led.entries}
    for n, group in enumerate(chunks, 1):
        with tempfile.TemporaryDirectory(prefix="inbox-round-") as tmp:
            tmp = pathlib.Path(tmp)
            for f in group:
                shutil.move(str(f), tmp / f.name)
            recs = ingest.import_inbox(led, tmp, by_id)
        c = collections.Counter(r["stage"] for r in recs or [])
        print(f"{ingest.now():%H:%M} round {led.round}: imported {dict(c)}; registry {len(led.entries)}", flush=True)

    new_ids = {e["id"] for e in led.entries} - before
    rebuild_counts(led)
    save(led)
    total = len(corpus)
    write_progress(led, total, f"Imported {len(new_ids)} new entries from the batched Savant workers.")
    decided = len({r["ghsa"] for r in led.records if r["stage"] != "error"})
    print(f"done: round {led.round}, {len(led.entries)} entries, {decided:,} of {total:,} advisories decided "
          f"({100 * decided / total:.1f}%); {len(new_ids)} entries added", flush=True)
    if args.push:
        ingest.push(led, led.round, "main")


if __name__ == "__main__":
    main()
