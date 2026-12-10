"""Extra ledger workers on the user's own subscriptions (Codex CLI, Claude Code CLI), next to the Savant build.

Takes advisories from the end of the build's queue (ingest.py works from the start), in batches grouped by CWE,
decides each batch with tools/sub_worker.py, and leaves the decisions in the build's inbox folder, which
ingest.py imports at the start of its next round, checks, and records with the worker's model name.
Never touches the ledger itself and never pushes.

Models are given as spec|key=value|..., with keys threads (default 1), size (advisories per batch, default 40),
entries (registry entries shown, default 3000) and existing (1 = keep only matches to existing entries). On the
100-case benchmark (bench/results/grade_sub.md) Claude Haiku 5.5 in batches of 10 scored 97/100, while the GPT
models called too many bugs new but were almost always right when they matched an existing entry; so GPT runs with
existing=1, and the advisories it doesn't match are left for the other models.

After three failed batches in a row (for example when a subscription's usage limit is reached) a thread waits 30
minutes and tries again. Everything stops at --until, and no new batch starts while a file named PAUSE or STOP
exists in the work folder. Advisories handed out are listed in claimed.txt there, and those a model declined in
declined_<model>.txt, so a restart doesn't hand them out again; a failed batch is released for a later try.

Usage: python -I -X utf8 -u sub_inbox.py
           --models "claude:claude-haiku-5-5|threads=3|size=10,codex:gpt-6.1-terra@high|threads=2|existing=1"
           --corpus <h1 reports>,<github-reviewed> --inbox D:/Downloads/inbox --work D:/Downloads/sub-work
"""

import argparse
import collections
import datetime as dt
import importlib.util
import json
import os
import pathlib
import re
import sys
import threading
import time

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest)
sys.path.insert(0, str(HERE))  # python -I doesn't put the script's folder on the path
import sub_worker  # noqa: E402


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


class Queue:
    """Hands out batches from the end of the corpus, never the same advisory twice."""

    def __init__(self, corpus: list[dict], ledger: pathlib.Path, work: pathlib.Path):
        self.corpus, self.ledger, self.work, self.lock = corpus, ledger, work, threading.Lock()
        self.claimed_path = work / "claimed.txt"
        self.claimed = set(self.claimed_path.read_text().split()) if self.claimed_path.exists() else set()
        self.in_flight: set[str] = set()
        self.declined: dict[str, set[str]] = {}

    def _declined_path(self, spec_: str) -> pathlib.Path:
        return self.work / f"declined_{re.sub(r'[^A-Za-z0-9.]+', '_', spec_)}.txt"

    def declined_by(self, spec_: str) -> set[str]:
        if spec_ not in self.declined:
            p = self._declined_path(spec_)
            self.declined[spec_] = set(p.read_text().split()) if p.exists() else set()
        return self.declined[spec_]

    def _done(self) -> set[str]:
        done = set()
        for line in (self.ledger / "log.jsonl").read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("stage") != "error":
                done.add(r["ghsa"])
        return done

    def take(self, spec_: str, size: int) -> list[dict]:
        with self.lock:
            skip = self._done() | self.claimed | self.in_flight | self.declined_by(spec_)
            tail = [f for f in reversed(self.corpus) if f["id"] not in skip][: size * 4]
            if not tail:
                return []
            # group similar weaknesses: take the most common first CWE among the next few batches' worth
            key = collections.Counter(f["cwes"][0] if f["cwes"] else "~" for f in tail).most_common(1)[0][0]
            same = [f for f in tail if (f["cwes"][0] if f["cwes"] else "~") == key]
            batch = (same + [f for f in tail if f not in same])[: size]
            self.in_flight |= {f["id"] for f in batch}
            return batch

    def finish(self, batch: list[dict], decided: set[str], spec_: str | None = None) -> None:
        """Advisories in decided are claimed for good; the rest go back to the queue, and if spec_ is given they
        are never handed to that model again."""
        with self.lock:
            ids = {f["id"] for f in batch}
            self.in_flight -= ids
            if decided:
                self.claimed |= decided
                with open(self.claimed_path, "a") as fh:
                    fh.write("".join(i + "\n" for i in sorted(decided)))
            if spec_ and ids - decided:
                self.declined_by(spec_).update(ids - decided)
                with open(self._declined_path(spec_), "a") as fh:
                    fh.write("".join(i + "\n" for i in sorted(ids - decided)))


def index_for(ledger: pathlib.Path, batch: list[dict], max_entries: int) -> list[str]:
    entries = json.loads((ledger / "registry.json").read_text(encoding="utf-8"))["entries"]
    shown = ingest.shortlist(entries, sorted({c for f in batch for c in f["cwes"]}), max_entries)
    return [ingest.index_line(e) for e in shown]


def worker(name: str, spec_: str, opts: dict, q: Queue, args, stats: dict, stop: threading.Event) -> None:
    fails, batches = 0, 0
    work = pathlib.Path(args.work)
    while not stop.is_set():
        if now() >= args.until_dt or any((work / f).exists() for f in ("PAUSE", "STOP")):
            break
        if args.max_batches and batches >= args.max_batches:
            break
        batch = q.take(spec_, opts["size"])
        if not batch:
            break
        batches += 1
        prompt = sub_worker.build_prompt(index_for(pathlib.Path(args.ledger), batch, opts["entries"]),
                                         [(f["id"], f["text"]) for f in batch])
        try:
            out = sub_worker.call(spec_, prompt, timeout=args.timeout)
            ids = {f["id"] for f in batch}
            decisions = [d for d in out["decisions"] if isinstance(d, dict) and d.get("ghsa") in ids]
            if opts["existing"]:
                decisions = [d for d in decisions if d.get("decision") == "existing" and d.get("id")]
            decided = {d["ghsa"] for d in decisions}
            doc = {"worker": f"{spec_} {name}", "decisions": decisions}
            tmp = pathlib.Path(args.inbox) / f".{name}-{int(time.time())}.tmp"
            final = pathlib.Path(args.inbox) / f"{spec_.replace(':', '_').replace('@', '_')}-{name}-{int(time.time())}.json"
            if decisions:
                tmp.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
                os.replace(tmp, final)  # the build only reads *.json, so it never sees a half-written file
            # a model that keeps only matches declines the rest; for the others, missing answers just go back
            q.finish(batch, decided, spec_ if opts["existing"] else None)
            fails = 0
            c = collections.Counter(d.get("decision") for d in out["decisions"] if isinstance(d, dict))
            with q.lock:
                stats[spec_] += len(decided)
            print(f"{now():%H:%M} {spec_} {name}: {len(decided)}/{len(batch)} kept in {out['seconds']:.0f}s "
                  f"(answers {dict(c)}); {stats[spec_]} by this model so far", flush=True)
        except Exception as e:  # noqa: BLE001
            q.finish(batch, set())
            fails += 1
            print(f"{now():%H:%M} {spec_} {name}: batch failed ({fails} in a row): {str(e)[:200]}", flush=True)
            wait = 1800 if fails >= 3 else 60 * fails  # three in a row: likely a usage limit, so wait it out
            if fails >= 3:
                print(f"{now():%H:%M} {spec_} {name}: waiting 30 minutes after three failures in a row", flush=True)
            stop.wait(wait)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--models", required=True, help="spec=threads,... e.g. codex:gpt-6.2-sol@high=2")
    ap.add_argument("--corpus", required=True)
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--inbox", required=True)
    ap.add_argument("--work", required=True)
    ap.add_argument("--timeout", type=int, default=3600, help="seconds for one batch")
    ap.add_argument("--max-batches", type=int, default=0, help="batches per thread, then stop (0 = no limit; for pilots)")
    ap.add_argument("--until", default="2026-12-12T23:00:00+00:00")
    args = ap.parse_args()
    args.until_dt = dt.datetime.fromisoformat(args.until)
    pathlib.Path(args.work).mkdir(parents=True, exist_ok=True)
    pathlib.Path(args.inbox).mkdir(parents=True, exist_ok=True)
    print(f"{now():%H:%M} loading the corpus...", flush=True)
    corpus = ingest.load_corpus(args.corpus, 300)
    q = Queue(corpus, pathlib.Path(args.ledger), pathlib.Path(args.work))
    print(f"{now():%H:%M} {len(corpus):,} advisories; {len(q.claimed):,} already handed out", flush=True)
    stats, stop, threads = collections.Counter(), threading.Event(), []
    for item in [m for m in args.models.split(",") if m]:
        spec_, *kvs = item.split("|")
        opts = {"threads": 1, "size": 40, "entries": 3000, "existing": 0}
        opts.update({k: int(v) for k, v in (kv.split("=", 1) for kv in kvs)})
        print(f"{now():%H:%M} {spec_}: {opts}", flush=True)
        for k in range(opts["threads"]):
            t = threading.Thread(target=worker, args=(f"w{k + 1}", spec_, opts, q, args, stats, stop), daemon=True)
            t.start()
            threads.append(t)
    try:
        for t in threads:
            t.join()
    except KeyboardInterrupt:
        stop.set()
    print(f"{now():%H:%M} done: {dict(stats)}", flush=True)


if __name__ == "__main__":
    main()
