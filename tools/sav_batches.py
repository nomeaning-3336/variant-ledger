"""Finish the ledger's remaining advisories with batched SubQ Savant calls, one slice of the queue per worker.

tools/ingest.py decides one advisory per Savant call and sends the whole registry index every time: at 3,990
entries that is about 405k input tokens per advisory, so the ~15,800 advisories left would cost roughly $700-1,000
at SubQ's list price. This script sends the same index once per batch of advisories instead, the way the inbox
workers in tools/sub_inbox.py already work, which brings the same work to a few tens of dollars.

A run works one slice of the queue: --prepare N writes N disjoint slice files into the work folder, and a worker
takes one of them with --slice-file. Decisions go to the build's inbox in the format sub_inbox.py writes, so
tools/ingest.py imports them, checks them against the registry and records them as one round. This script never
writes to the ledger itself and never pushes.

Usage:
  python -I -X utf8 -u tools/sav_batches.py --prepare 10 --corpus <h1 reports>,<github-reviewed> --work D:/Downloads/sav-work
  python -I -X utf8 -u tools/sav_batches.py --slice-file D:/Downloads/sav-work/slice_03.json \
      --inbox D:/Downloads/inbox --work D:/Downloads/sav-work [--size 20] [--effort high] [--max-batches 0]
"""

import argparse
import collections
import datetime as dt
import importlib.util
import json
import os
import pathlib
import sys
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ingest)
sys.path.insert(0, str(HERE))  # python -I doesn't put the script's folder on the path
import sub_worker  # noqa: E402

LOCK_STALE = 300  # seconds without a heartbeat before another process may take a slice over


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def load_done(ledger: pathlib.Path) -> set[str]:
    """Advisories the ledger already has an answer for; the ones that only ever failed are still to do."""
    done = set()
    for line in (ledger / "log.jsonl").read_text(encoding="utf-8").splitlines():
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if r.get("stage") != "error":
            done.add(r["ghsa"])
    return done


def registry_entries(ledger: pathlib.Path) -> list[dict]:
    return json.loads((ledger / "registry.json").read_text(encoding="utf-8"))["entries"]


def load_corpus(args) -> list[dict]:
    """The corpus in ingest.py's order, read once from the advisory folders and then from a cache file in the
    work folder: reading 45,000 advisory files takes minutes on Windows, and every worker needs the same list."""
    cache = pathlib.Path(args.work) / "corpus.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    corpus = ingest.load_corpus(args.corpus, 300)
    pathlib.Path(args.work).mkdir(parents=True, exist_ok=True)
    tmp = cache.with_suffix(".tmp")
    tmp.write_text(json.dumps(corpus, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, cache)
    return corpus


def prepare(args) -> int:
    """Split the advisories still to do into N disjoint slices, so N workers can run side by side. Each slice
    file carries the advisory texts, so a worker never has to read the 45,000 advisory files itself."""
    corpus = load_corpus(args)
    done = load_done(pathlib.Path(args.ledger))
    work = pathlib.Path(args.work)
    work.mkdir(parents=True, exist_ok=True)
    busy = set()
    for name in [s for s in args.exclude.split(",") if s]:  # slices a worker is still on: leave them to it
        for f in json.loads((work / f"{name}.json").read_text(encoding="utf-8"))["findings"]:
            if f["id"] not in done:
                busy.add(f["id"])
    pending = [f for f in corpus if f["id"] not in done and f["id"] not in busy]
    for k in range(args.prepare):
        part = pending[k::args.prepare]
        path = work / f"{args.prefix}_{k:02d}.json"
        path.write_text(json.dumps({"made": now().isoformat(timespec="seconds"), "findings": part},
                                   ensure_ascii=False), encoding="utf-8")
        print(f"{path}: {len(part):,} advisories", flush=True)
    print(f"{len(pending):,} of {len(corpus):,} advisories still to do, in {args.prepare} slices"
          + (f"; {len(busy):,} left to the workers on {args.exclude}" if busy else ""), flush=True)
    return 0


def check_decisions(out: dict, batch: list[dict], ids_in_registry: set[str]) -> tuple[list[dict], list[str]]:
    """Keep the answers the build's inbox import would accept, in batch order; return them and the ids it
    would refuse. An answer is refused when the advisory has no answer, when an "existing" id isn't in the
    registry, when a new entry has no name or mechanism, or when "same_as" names something this batch hasn't
    already written an entry for."""
    first = {}
    for d in out["decisions"]:
        if isinstance(d, dict) and d.get("ghsa"):
            first.setdefault(str(d["ghsa"]), d)  # a repeated answer: the first one counts
    accepted, written = [], set()
    for f in batch:
        d = first.get(f["id"])
        if not isinstance(d, dict):
            continue
        decision = d.get("decision")
        conf = d.get("confidence")
        conf = float(conf) if isinstance(conf, (int, float)) and not isinstance(conf, bool) and 0 <= conf <= 1 else 0.7
        rec = {"ghsa": f["id"], "decision": decision, "confidence": round(conf, 2)}
        if decision == "existing":
            eid = str(d.get("id") or "").strip()
            if eid not in ids_in_registry:
                continue
            rec["id"] = eid
        elif decision == "new":
            same = str(d.get("same_as") or "").strip()
            if same:
                if same not in written:
                    continue
                rec["same_as"] = same
            else:
                e = d.get("entry")
                if not isinstance(e, dict) or not e.get("name") or not e.get("mechanism"):
                    continue
                e = dict(e)
                parent = str(e.get("parent") or "").strip() or None
                e["parent"] = parent if parent in ids_in_registry else None
                e["name"] = str(e["name"])
                e["mechanism"] = str(e["mechanism"])
                e["domains"] = [str(x) for x in e["domains"]] if isinstance(e.get("domains"), list) else []
                for key in ("preconditions", "check"):
                    e[key] = [str(x) for x in e[key]] if isinstance(e.get(key), list) else []
                e["attacker"] = str(e.get("attacker") or "")
                e["proof"] = str(e.get("proof") or "")
                rec["entry"] = e
                written.add(f["id"])
        elif decision != "unclear":
            continue
        accepted.append(rec)
    kept = {r["ghsa"] for r in accepted}
    return accepted, [f["id"] for f in batch if f["id"] not in kept]


def run(args, ledger: pathlib.Path, work: pathlib.Path, inbox: pathlib.Path, name: str, touch) -> int:
    entries: list[dict] = []
    ids_in_registry: set[str] = set()
    index: list[str] | None = None

    def refresh() -> None:
        """Read the registry again, so entries the build has imported since this worker started are seen."""
        nonlocal entries, ids_in_registry, index
        entries = registry_entries(ledger)
        ids_in_registry = {e["id"] for e in entries}
        # One index for every batch while the registry fits, so each call's prompt starts with the same text and
        # SubQ's prompt cache pays for it once.
        index = [ingest.index_line(e) for e in entries] if len(entries) <= args.entries else None

    refresh()
    findings = json.loads(pathlib.Path(args.slice_file).read_text(encoding="utf-8"))["findings"]
    done = load_done(ledger)
    decided_path = work / f"decided_{name}.txt"
    decided = set(decided_path.read_text().split()) if decided_path.exists() else set()
    todo = [f for f in findings if f["id"] not in done and f["id"] not in decided]
    todo.sort(key=lambda f: (f["cwes"][0] if f["cwes"] else "~", f["id"]))  # batches of one kind of weakness
    batches = [todo[i:i + args.size] for i in range(0, len(todo), args.size)]
    if args.max_batches:
        batches = batches[: args.max_batches]
    print(f"{now():%H:%M} {name}: {len(todo):,} advisories in {len(batches)} batches of {args.size}; "
          f"{len(entries):,} registry entries; subq:{args.model}@{args.effort}", flush=True)

    totals, failures, kept_all = collections.Counter(), 0, 0
    for n, batch in enumerate(batches, 1):
        if n > 1 and (n - 1) % args.refresh == 0:
            refresh()
        idx = index if index is not None else [
            ingest.index_line(e) for e in
            ingest.shortlist(entries, sorted({c for f in batch for c in f["cwes"]}), args.entries)]
        prompt = sub_worker.build_prompt(idx, [(f["id"], f["text"]) for f in batch])
        out, err = None, None
        for attempt in range(args.retries + 1):
            try:
                out, err = sub_worker.call(f"subq:{args.model}@{args.effort}", prompt, timeout=args.timeout), None
                break
            except Exception as e:  # noqa: BLE001 - one bad batch must not end the slice
                err = str(e)[:300]
                if attempt < args.retries:
                    time.sleep(30 * (attempt + 1))
        touch()
        if out is None:
            failures += 1
            with open(work / f"failed_{name}.txt", "a", encoding="utf-8") as fh:
                fh.write("".join(f["id"] + "\n" for f in batch))
            print(f"{now():%H:%M} {name} batch {n}/{len(batches)}: FAILED ({err}); {failures} in a row", flush=True)
            if failures >= 3:
                print(f"{now():%H:%M} {name}: stopping after three failed batches in a row", flush=True)
                return 1
            continue
        failures = 0
        accepted, rejected = check_decisions(out, batch, ids_in_registry)
        if accepted:
            doc = {"worker": f"subq:{args.model}@{args.effort} {name}", "decisions": accepted}
            tmp = inbox / f".{name}-{int(time.time())}.tmp"
            final = inbox / f"sav_{name}_{int(time.time())}.json"
            tmp.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
            os.replace(tmp, final)  # the build only reads *.json, so it never sees a half-written file
            with open(decided_path, "a", encoding="utf-8") as fh:
                fh.write("".join(d["ghsa"] + "\n" for d in accepted))
        if rejected:
            with open(work / f"rejected_{name}.txt", "a", encoding="utf-8") as fh:
                fh.write("".join(i + "\n" for i in rejected))
        kept_all += len(accepted)
        tin, tout, cached = out.get("tokens_in") or 0, out.get("tokens_out") or 0, out.get("cached") or 0
        totals.update({"in": tin, "out": tout, "cached": cached})
        c = collections.Counter(d["decision"] for d in accepted)
        print(f"{now():%H:%M} {name} batch {n}/{len(batches)}: {len(accepted)}/{len(batch)} kept {dict(c)} "
              f"in {out['seconds']:.0f}s (in {tin:,}, cached {cached:,}, out {tout:,}); {kept_all:,} kept so far",
              flush=True)
    cost = (totals["in"] - totals["cached"]) / 1e6 * 0.10 + totals["cached"] / 1e6 * 0.01 + totals["out"] / 1e6 * 0.50
    print(f"{now():%H:%M} {name}: done, {kept_all:,} decisions in {len(batches)} batches; tokens in "
          f"{totals['in']:,} (cached {totals['cached']:,}), out {totals['out']:,}; about ${cost:.2f} at list price",
          flush=True)
    return 0


def work(args) -> int:
    ledger, work_dir, inbox = pathlib.Path(args.ledger), pathlib.Path(args.work), pathlib.Path(args.inbox)
    work_dir.mkdir(parents=True, exist_ok=True)
    inbox.mkdir(parents=True, exist_ok=True)
    name = pathlib.Path(args.slice_file).stem
    lock = work_dir / f"{name}.lock"
    exit_marker = work_dir / f"{name}.exit"

    def touch():
        lock.write_text(json.dumps({"pid": os.getpid(), "ts": time.time()}), encoding="utf-8")

    def heartbeat():  # keeps the lock fresh during a long call, so only a dead worker's lock goes stale
        while True:
            time.sleep(60)
            try:
                touch()
            except OSError:
                return

    if lock.exists():  # a second copy on the same slice would pay twice for the same answers
        try:
            held = json.loads(lock.read_text(encoding="utf-8"))
        except ValueError:
            held = {}
        if time.time() - float(held.get("ts") or 0) < LOCK_STALE:
            print(f"{name} is already being worked (pid {held.get('pid')}); not starting a second copy", flush=True)
            return 2
    exit_marker.unlink(missing_ok=True)  # whoever watches the slice waits for this file instead
    touch()
    threading.Thread(target=heartbeat, daemon=True).start()
    try:
        code = run(args, ledger, work_dir, inbox, name, touch)
    finally:
        lock.unlink(missing_ok=True)
    exit_marker.write_text(str(code), encoding="utf-8")
    return code


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", help="comma-separated folders of advisory JSON files, as ingest.py takes (--prepare only)")
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--work", required=True, help="folder for slice files, per-slice state and logs")
    ap.add_argument("--prepare", type=int, default=0, help="write this many disjoint slice files into --work and exit")
    ap.add_argument("--prefix", default="slice", help="name of the slice files --prepare writes (slice_00.json, ...)")
    ap.add_argument("--exclude", default="", help="comma-separated slice names whose remaining advisories a worker is still on")
    ap.add_argument("--slice-file", help="the slice this worker takes")
    ap.add_argument("--inbox", help="folder the build imports decisions from")
    ap.add_argument("--model", default="subq-savant-1.4")
    ap.add_argument("--effort", default="high", choices=["low", "high", "max"])
    ap.add_argument("--size", type=int, default=20, help="advisories per call")
    ap.add_argument("--entries", type=int, default=20000, help="registry entries shown per call")
    ap.add_argument("--timeout", type=int, default=1800, help="seconds for one call")
    ap.add_argument("--retries", type=int, default=2, help="retries of one failed batch")
    ap.add_argument("--max-batches", type=int, default=0, help="stop after this many batches (0 = the whole slice)")
    ap.add_argument("--refresh", type=int, default=10, help="batches between re-reads of the registry")
    args = ap.parse_args()
    if args.prepare:
        if not args.corpus:
            ap.error("--prepare needs --corpus")
        sys.exit(prepare(args))
    if not args.slice_file or not args.inbox:
        ap.error("--slice-file and --inbox are needed to work a slice")
    sys.exit(work(args))


if __name__ == "__main__":
    main()
