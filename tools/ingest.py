"""Unattended ledger builder: public security advisories -> a registry of reusable vulnerability mechanisms.

Runs on SubQ alone (Snap and Savant), with no one watching. Each round takes the next batch of advisories:

  1. Snap (Decisions API) picks the closest registry entry, or "new", with a confidence. Free and fast.
  2. Savant decides: the advisory maps to an existing entry, needs a new one (possibly under a broader
     "parent" entry), or is too vague to use.
       Phase A, the cold start: Savant decides every advisory. Snap's answers are only recorded, to measure
       how often its confident matches agree with Savant on real data.
       Phase B: Snap's confident matches (>= --skip-at) are accepted without Savant, except a sample that
       Savant still checks. The run switches to B on its own once Savant has been adding few entries and
       Snap's confident matches agree with it, and goes back to A if that agreement drops.
  3. One Savant call merges new entries from the same round that describe the same mechanism.
  4. The round's log lines, then the registry, are saved. A rerun resumes after the last saved round and
     retries advisories that failed.

Stops when the corpus is done, at --until (SubQ lists Savant as free until December 13), after three
failed rounds in a row, or when a file named STOP appears in the ledger directory.

Input: GitHub-reviewed advisories (github/advisory-database, CC-BY 4.0). Only public advisory text and the
registry's names and mechanisms are sent; the registry's instance lists are never sent, because some
reference findings that are not public. API keys are injected by the environment's network proxy.

Usage: tools/start.sh   (downloads the advisories if needed, then starts or resumes the build in the background)
   or: python ingest.py --corpus <advisory-database>/advisories/github-reviewed [--ledger ../ledger] [--effort max]
"""

import argparse
import collections
import concurrent.futures as cf
import datetime as dt
import json
import os
import pathlib
import random
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request

import yaml

SUBQ = "https://api.subq.ai/v1"
# On GitHub Actions the key comes from the SUBQ_API_KEY secret; in a Claude cloud session the network proxy adds it
API_KEY = os.environ.get("SUBQ_API_KEY") or "proxy-injected"
SNAP_MODEL = "subq-snap-1.3"
SAVANT_MODEL = "subq-savant-1.4"
NEW = "new"
SNAP_OPTIONS = 2400  # SubQ allows 2,500 options in one choice question
SAVANT_TIMEOUT = 420  # seconds to wait for one answer; most take under two minutes, and a round waits for its slowest
WRITE_BUDGET = 900  # seconds for one advisory, retries included; past that it fails and is retried on the next start
# registry entries shown to Savant per call: about 100 input tokens each (2,938 entries made a 289k-token prompt),
# so 20,000 is about 2M tokens, half of Savant's 4M context. Past it, a CWE-ranked shortlist (see shortlist()).
SAVANT_INDEX = 20000
BASE_REGISTRY = pathlib.Path(__file__).resolve().parent / "base_registry.yaml"  # the hand-written starting entries
ATTRIBUTION = ("Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
               "Claude-Session: https://claude.ai/code/session_01CSZBUDuy1jUsCoEL6kk7tV")

WRITER = """You maintain a registry of reusable vulnerability mechanisms. Each entry describes one root mechanism
in target-independent terms, so a tester can look for the same kind of bug in an unrelated product.

Registry entries (id, broader parent entry in brackets, name, mechanism):
{index}

Decide how the security advisory relates to the registry:
- "existing": an entry already describes this bug's root mechanism at the same level of detail. A different
  product, language, framework or kind of data is not a reason for a new entry.
- "new": no entry describes it. If a broader entry covers the bug but the bug shows a distinct, reusable way
  that broader mechanism arises, one a tester would check for separately, write the new entry and give the
  broader entry's id as "parent". A plain instance of a broad class maps to the broad entry instead.
- "unclear": the advisory doesn't say enough to identify the mechanism.

A new entry must be target-independent: no product, package, vendor or file names anywhere in it. Use only
facts stated in the advisory.

Reply with one JSON object and nothing else:
{{"decision": "existing" or "new" or "unclear",
  "id": "<entry id, when existing>",
  "entry": {{"name": "<short mechanism name>", "parent": "<broader entry id, or null>", "domains": ["..."],
            "mechanism": "<1-3 sentences>", "preconditions": ["..."], "attacker": "<what the attacker must control>",
            "check": ["<step to test a new target for this mechanism>", "..."],
            "proof": "<what a convincing proof of concept looks like, including a control>"}},
  "confidence": <0.0-1.0>}}
Include "entry" only when the decision is "new"."""

MERGE = """Candidate registry entries were written in parallel from different security advisories. Group the
candidates that describe the same root mechanism at the same level of detail, so each group becomes one entry.
Candidates that share only a broad class but differ in how it arises stay in separate groups.

Reply with one JSON object and nothing else, listing every candidate id exactly once:
{"groups": [["T1", "T4"], ["T2"], ["T3"]]}"""


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def one_line(s) -> str:
    return " ".join(str(s or "").split())


def post(path: str, body: dict, timeout: int, retry_timeouts: bool = True, deadline: float | None = None) -> dict:
    """POST to SubQ, retrying rate limits, server errors and network failures with backoff and jitter, but never
    past the deadline (a time.time() value), when one is given. With retry_timeouts=False, a request that gets no
    answer within the timeout raises TimeoutError at once."""
    data = json.dumps(body).encode()
    last = None
    for attempt in range(8):
        wait = timeout if deadline is None else min(timeout, deadline - time.time())
        if wait < 1:
            break
        req = urllib.request.Request(
            SUBQ + path, data=data,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {API_KEY}"},
        )
        try:
            with urllib.request.urlopen(req, timeout=wait) as resp:
                return json.loads(resp.read())
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read()[:300]!r}"
            if e.code not in (408, 409, 429, 500, 502, 503, 504, 529):
                raise RuntimeError(last) from None
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError, ValueError) as e:
            if not retry_timeouts and (isinstance(e, TimeoutError) or isinstance(getattr(e, "reason", None), TimeoutError)):
                raise TimeoutError(f"no answer within {wait:.0f} s") from None
            last = repr(e)[:300]
        pause = min(300, 4 * 2 ** attempt) * (0.5 + random.random())
        if deadline is not None and time.time() + pause >= deadline:
            break
        time.sleep(pause)
    raise RuntimeError(f"gave up: {last or 'out of time'}")


def extract_json(text: str) -> dict:
    return json.loads(text[text.index("{"): text.rindex("}") + 1])


def load_corpus(roots: str, min_details: int) -> list[dict]:
    """Read every advisory under each comma-separated folder. Folders are worked on in the order given; within a
    folder the order is a fixed shuffle, the same on every run, so resuming is deterministic."""
    out = []
    for root in [r for r in roots.split(",") if r]:
        part = []
        for f in sorted(pathlib.Path(root).rglob("*.json")):
            try:
                a = json.loads(f.read_text())
            except (OSError, ValueError):
                continue
            details = (a.get("details") or "").strip()
            if a.get("withdrawn") or len(details) < min_details:
                continue
            meta = a.get("database_specific") or {}
            cwes = meta.get("cwe_ids") or []
            sev = (meta.get("severity") or "unknown").lower()
            text = f"Advisory {a['id']} ({sev}; {', '.join(cwes) or 'no CWE'})\n{(a.get('summary') or '').strip()}\n\n{details[:6000]}"
            part.append({"id": a["id"], "cwes": cwes, "text": text})
        random.Random(13).shuffle(part)
        out += part
    return out


def index_line(e: dict) -> str:
    parent = f" [under {e['parent']}]" if e.get("parent") else ""
    return f"- {e['id']}{parent}: {one_line(e['name'])}. {one_line(e['mechanism'])}"


def shortlist(entries: list[dict], cwes: list[str], limit: int) -> list[dict]:
    """All entries while they fit; past that, the starting entries plus those sharing a CWE, most used first."""
    if len(entries) <= limit:
        return entries
    base = [e for e in entries if e["id"].startswith("M")]
    rest = [e for e in entries if not e["id"].startswith("M")]
    want = set(cwes)
    rest.sort(key=lambda e: (not (want & set(e.get("cwes") or [])), -(e.get("count") or 0)))
    return base + rest[: limit - len(base)]


def snap(finding: dict, entries: list[dict]) -> dict:
    options = shortlist(entries, finding["cwes"], SNAP_OPTIONS)
    criteria = {e["id"]: f"{one_line(e['name'])}. {one_line(e['mechanism'])}"[:600] for e in options}
    criteria[NEW] = "None of the entries above describes the bug's root mechanism; it needs a new entry."
    body = {
        "model": SNAP_MODEL,
        "state": finding["text"],
        "questions": {"mechanism": {
            "type": "choice",
            "instructions": ("Which registry entry most specifically describes this security bug's root mechanism? "
                             "Judge the underlying mechanism, not the product or domain."),
            "criteria": criteria,
        }},
    }
    start = time.time()
    ans = post("/systemone", body, timeout=180, deadline=start + 300)["answers"]["mechanism"]
    probs = ans.get("probabilities") or {}
    return {
        "choice": ans["choice"],
        "confidence": round(ans.get("confidence") or 0, 4),
        "top3": [[k, round(v, 3)] for k, v in sorted(probs.items(), key=lambda kv: -kv[1])[:3]],
        "seconds": round(time.time() - start, 2),
    }


def problem_with(p, by_id: dict) -> str | None:
    if not isinstance(p, dict):
        return "no JSON object"
    decision = p.get("decision")
    if decision == "existing":
        return None if p.get("id") in by_id else f"unknown id {p.get('id')!r}"
    if decision == "new":
        e = p.get("entry")
        return None if isinstance(e, dict) and e.get("name") and e.get("mechanism") else "new entry without name or mechanism"
    return None if decision == "unclear" else f"bad decision {decision!r}"


def write(finding: dict, entries: list[dict], by_id: dict, effort: str) -> dict:
    index = "\n".join(index_line(e) for e in shortlist(entries, finding["cwes"], SAVANT_INDEX))
    body = {
        "model": SAVANT_MODEL,
        "reasoning_effort": effort,
        "max_tokens": 64000,
        "messages": [{"role": "system", "content": WRITER.format(index=index)},
                     {"role": "user", "content": finding["text"]}],
    }
    tokens_in = tokens_out = 0
    start, problem = time.time(), None
    for _ in range(3):
        try:
            resp = post("/chat/completions", body, timeout=SAVANT_TIMEOUT, retry_timeouts=False,
                        deadline=start + WRITE_BUDGET)
        except TimeoutError as e:
            if body["reasoning_effort"] == "high":
                return {"error": str(e), "tokens_in": tokens_in, "tokens_out": tokens_out,
                        "seconds": round(time.time() - start, 1)}
            body["reasoning_effort"] = "high"  # an unusually slow answer: try once more with less reasoning
            continue
        usage = resp.get("usage") or {}
        tokens_in += usage.get("prompt_tokens") or 0
        tokens_out += usage.get("completion_tokens") or 0
        choice = (resp.get("choices") or [{}])[0]
        try:
            parsed = extract_json((choice.get("message") or {}).get("content") or "")
        except ValueError:
            parsed = None
        if isinstance(parsed, dict) and parsed.get("id") is not None:
            parsed["id"] = str(parsed["id"]).strip()
        problem = problem_with(parsed, by_id)
        if problem is None:
            return {"parsed": parsed, "tokens_in": tokens_in, "tokens_out": tokens_out,
                    "seconds": round(time.time() - start, 1), "effort": body["reasoning_effort"]}
        if choice.get("finish_reason") == "length":
            body["reasoning_effort"] = "high"  # ran out of room while reasoning: think less on the retry
    return {"error": problem, "tokens_in": tokens_in, "tokens_out": tokens_out, "seconds": round(time.time() - start, 1)}


def merge_groups(proposals: list[tuple[str, dict]]) -> list[list[str]]:
    ids = [t for t, _ in proposals]
    if len(ids) < 2:
        return [[t] for t in ids]
    listing = "\n".join(f"- {t}: {one_line(e.get('name'))}. {one_line(e.get('mechanism'))}" for t, e in proposals)
    body = {"model": SAVANT_MODEL, "reasoning_effort": "high", "max_tokens": 32000,
            "messages": [{"role": "system", "content": MERGE}, {"role": "user", "content": listing}]}
    try:
        resp = post("/chat/completions", body, timeout=600, deadline=time.time() + 900)
        groups = extract_json(resp["choices"][0]["message"]["content"] or "")["groups"]
        if sorted(t for g in groups for t in g) != sorted(ids) or any(not g for g in groups):
            raise ValueError("groups don't list every candidate exactly once")
        return [sorted(g, key=lambda t: int(t[1:])) for g in groups]
    except Exception:  # noqa: BLE001 - keeping candidates apart is the safe fallback
        return [[t] for t in ids]


def safe(fn, *args) -> dict:
    start = time.time()
    try:
        return fn(*args)
    except Exception as e:  # noqa: BLE001
        return {"error": repr(e)[:300], "seconds": round(time.time() - start, 1)}


class Ledger:
    def __init__(self, path: pathlib.Path):
        self.path = path
        path.mkdir(parents=True, exist_ok=True)
        reg = path / "registry.json"
        if reg.exists():
            doc = json.loads(reg.read_text())
            self.round, self.entries = doc["round"], doc["entries"]
        else:
            self.round, self.entries = 0, yaml.safe_load(BASE_REGISTRY.read_text())
        for e in self.entries:
            e.pop("instances", None)  # notes on findings that aren't public never go into the ledger
        self.by_id = {e["id"]: e for e in self.entries}
        self.next_id = 1 + max([int(e["id"][1:]) for e in self.entries if e["id"].startswith("N")] or [0])
        self.records = self._load_log()
        state = path / "state.json"
        self.phase = json.loads(state.read_text()).get("phase", "A") if state.exists() else "A"

    def _load_log(self) -> list[dict]:
        """Read the log, dropping lines from a round whose registry was never saved (a crash mid-save)."""
        log = self.path / "log.jsonl"
        if not log.exists():
            return []
        kept, dropped = [], 0
        for line in log.read_text().splitlines():
            try:
                r = json.loads(line)
            except ValueError:
                dropped += 1
                continue
            if r["round"] <= self.round:
                kept.append(r)
            else:
                dropped += 1
        if dropped:
            log.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in kept))
        return kept

    def done_ids(self) -> set[str]:
        return {r["ghsa"] for r in self.records if r["stage"] != "error"}  # failed ones are retried

    def commit(self, rnd: int, recs: list[dict]) -> None:
        with open(self.path / "log.jsonl", "a") as f:
            f.write("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in recs))
            f.flush()
            os.fsync(f.fileno())
        tmp = self.path / "registry.json.tmp"
        tmp.write_text(json.dumps({"round": rnd, "entries": self.entries}, ensure_ascii=False, indent=1))
        os.replace(tmp, self.path / "registry.json")
        (self.path / Journal.NAME).unlink(missing_ok=True)  # its answers were given against the old registry
        self.round = rnd
        self.records.extend(recs)


class Journal:
    """Answers received for the round in progress, saved as they arrive, so a restart mid-round asks only for
    the rest. An answer is reused only while the saved registry is the one it was given against; saving a
    round deletes the file."""
    NAME = "pending.jsonl"

    def __init__(self, led: Ledger):
        self.path, self.base, self.lock, self.saved = led.path / self.NAME, led.round, threading.Lock(), {}
        lines = self.path.read_text().splitlines() if self.path.exists() else []
        for line in lines:
            try:
                r = json.loads(line)
                if r["base"] == self.base:
                    self.saved[(r["kind"], r["ghsa"])] = r["out"]
            except (ValueError, KeyError, TypeError):
                continue  # a line cut short by a crash

    def get(self, kind: str, ghsa: str) -> dict | None:
        return self.saved.get((kind, ghsa))

    def put(self, kind: str, ghsa: str, out: dict) -> None:
        if "error" in out:
            return  # failures are asked again
        line = json.dumps({"base": self.base, "kind": kind, "ghsa": ghsa, "out": out}, ensure_ascii=False) + "\n"
        with self.lock, open(self.path, "a") as f:
            f.write(line)


def run_round(led: Ledger, rnd: int, batch: list[dict], args) -> tuple[list[dict], list[dict], float, str]:
    """Decide one batch. Changes nothing in the ledger: apply() does that if the round is kept.
    Returns the records, the new entries, the share of advisories that failed, and where the time went."""
    t0, journal = time.time(), Journal(led)
    reused = sum(journal.get("write", f["id"]) is not None for f in batch)

    def ask_snap(f):
        s = journal.get("snap", f["id"])
        if s is None:
            s = safe(snap, f, led.entries)
            journal.put("snap", f["id"], s)
        return s

    with cf.ThreadPoolExecutor(16) as pool:
        snaps = list(pool.map(ask_snap, batch))
    t1 = time.time()
    recs, to_savant = [], []
    for f, s in zip(batch, snaps):
        rec = {"ghsa": f["id"], "round": rnd, "phase": led.phase, "snap": s}
        confident = "error" not in s and s["choice"] != NEW and s["confidence"] >= args.skip_at
        if led.phase == "B" and confident and random.random() >= args.audit:
            rec.update(stage="snap", final=s["choice"])
        else:
            rec["audit"] = led.phase == "B" and confident
            to_savant.append((f, rec))
        recs.append(rec)

    streak, lock = [0], threading.Lock()  # failed answers in a row

    def decide(fr):
        out = journal.get("write", fr[0]["id"])
        if out is not None:
            return out
        if streak[0] >= 10:  # SubQ is failing: don't spend each advisory's full budget finding that out again
            return {"error": "skipped: the last 10 Savant calls failed"}
        out = safe(write, fr[0], led.entries, led.by_id, args.effort)
        journal.put("write", fr[0]["id"], out)
        with lock:
            streak[0] = streak[0] + 1 if "error" in out else 0
        return out

    with cf.ThreadPoolExecutor(args.workers) as pool:
        outs = list(pool.map(decide, to_savant))
    t2 = time.time()
    proposals = []  # (temp id, entry, finding, record)
    for (f, rec), w in zip(to_savant, outs):
        rec["savant"] = {k: w.get(k) for k in ("tokens_in", "tokens_out", "seconds", "effort", "error") if w.get(k) is not None}
        if "error" in w:
            rec.update(stage="error", final=None)
            continue
        p = w["parsed"]
        rec["savant"].update(decision=p["decision"], confidence=p.get("confidence"))
        if p["decision"] == "existing":
            rec.update(stage="savant", final=p["id"])
        elif p["decision"] == "unclear":
            rec.update(stage="unclear", final=None)
        else:
            temp = f"T{len(proposals) + 1}"
            proposals.append((temp, p["entry"], f, rec))
            rec.update(stage="savant", final=temp)

    new_entries = make_entries(led, rnd, proposals, recs)
    timing = f"Snap {t1 - t0:.0f} s, Savant {(t2 - t1) / 60:.0f} min, merge {time.time() - t2:.0f} s"
    if reused:
        timing += f"; {reused} answers reused from before a restart"
    # Snap failures don't count: Savant decides whenever Snap has no answer
    failed = sum(1 for r in recs if r["stage"] == "error")
    return recs, new_entries, failed / max(1, len(batch)), timing


def make_entries(led: Ledger, rnd: int, proposals: list[tuple], recs: list[dict]) -> list[dict]:
    """Merge a round's proposed entries that describe the same mechanism, give them ids, and point the
    round's records (whose "final" holds a temporary id) at them."""
    groups = merge_groups([(t, e) for t, e, _, _ in proposals])
    prop = {t: (e, f) for t, e, f, _ in proposals}
    assigned, new_entries = {}, []
    for g in groups:
        e, f = prop[g[0]]
        nid = f"N{led.next_id + len(new_entries):05d}"
        entry = {
            "id": nid, "name": one_line(e["name"]),
            "parent": e.get("parent") if e.get("parent") in led.by_id else None,
            "domains": e.get("domains") or [], "mechanism": one_line(e["mechanism"]),
            "preconditions": e.get("preconditions") or [], "attacker": e.get("attacker") or "",
            "check": e.get("check") or [], "proof": e.get("proof") or "",
            "cwes": sorted({c for t in g for c in prop[t][1]["cwes"]}),
            "status": "candidate", "created_round": rnd, "source": f["id"], "count": 0, "examples": [],
        }
        new_entries.append(entry)
        for t in g:
            assigned[t] = nid
    for rec in recs:
        if rec.get("final") in assigned:
            rec["final"] = assigned[rec["final"]]
    return new_entries


def import_inbox(led: Ledger, inbox: pathlib.Path, corpus_by_id: dict) -> list[dict] | None:
    """Fold in decisions other workers (Claude Haiku subagents) wrote to the inbox, as one round of their own.

    Each file is {"worker": "...", "decisions": [{"ghsa", "decision", "id" | "entry" | "same_as", "confidence"}]}.
    Decisions that don't check out are recorded as failed, so Savant redoes those advisories later."""
    files = sorted(inbox.glob("*.json")) if inbox.is_dir() else []
    if not files:
        return None
    rnd, done, recs, proposals, read = led.round + 1, led.done_ids(), [], [], []
    for path in files:
        try:
            doc = json.loads(path.read_text())
            decisions = doc["decisions"]
        except (OSError, ValueError, KeyError, TypeError):
            (inbox / "bad").mkdir(exist_ok=True)
            os.replace(path, inbox / "bad" / path.name)
            continue
        first_new = {}  # advisory -> temporary id, so "same_as" can point at an entry written earlier in the file
        for d in decisions if isinstance(decisions, list) else []:
            g = d.get("ghsa") if isinstance(d, dict) else None
            if g not in corpus_by_id or g in done or any(r["ghsa"] == g for r in recs):
                continue
            rec = {"ghsa": g, "round": rnd, "phase": led.phase, "snap": {},
                   "worker": str(doc.get("worker") or path.stem)[:80], "confidence": d.get("confidence")}
            p = {"decision": d.get("decision"), "id": str(d.get("id") or "").strip() or None, "entry": d.get("entry")}
            if p["decision"] == "new" and d.get("same_as"):
                temp = first_new.get(d["same_as"])
                rec.update(stage="inbox", final=temp) if temp else rec.update(stage="error", final=None)
            elif problem_with(p, led.by_id) is not None:
                rec.update(stage="error", final=None)
            elif p["decision"] == "existing":
                rec.update(stage="inbox", final=p["id"])
            elif p["decision"] == "unclear":
                rec.update(stage="inbox-unclear", final=None)
            else:
                temp = f"T{len(proposals) + 1}"
                proposals.append((temp, p["entry"], corpus_by_id[g], rec))
                first_new[g] = temp
                rec.update(stage="inbox", final=temp)
            recs.append(rec)
        read.append(path)
    if recs:
        apply(led, recs, make_entries(led, rnd, proposals, recs))
        led.commit(rnd, recs)
    (inbox / "done").mkdir(exist_ok=True)
    for path in read:  # only after the round is saved, so a crash can't lose these decisions
        os.replace(path, inbox / "done" / path.name)
    return recs or None


def apply(led: Ledger, recs: list[dict], new_entries: list[dict]) -> None:
    """Add a round's new entries and count its mappings. Called only for rounds that are kept."""
    for e in new_entries:
        led.entries.append(e)
        led.by_id[e["id"]] = e
    led.next_id += len(new_entries)
    for rec in recs:
        if rec.get("final"):
            e = led.by_id[rec["final"]]
            e["count"] = (e.get("count") or 0) + 1
            if len(e.setdefault("examples", [])) < 5:
                e["examples"].append(rec["ghsa"])


def window_stats(led: Ledger, args) -> dict:
    """The new-entry rate is measured over the last 600 advisories Savant decided. Snap's agreement is measured over
    the last 100 of its confident matches that Savant also decided, however far back: in phase B only the audited
    sample reaches Savant, so a 600-advisory window holds a handful of them, never the 50 a phase change needs."""
    savant_decided = [r for r in led.records if r["stage"] in ("savant", "unclear")]
    decided = savant_decided[-600:]
    confident = [r for r in savant_decided if r["snap"].get("choice") not in (None, NEW)
                 and (r["snap"].get("confidence") or 0) >= args.skip_at][-100:]
    return {
        "window": len(decided),
        "new_rate": sum(r["savant"].get("decision") == "new" for r in decided) / len(decided) if decided else None,
        "snap_confident": len(confident),
        "snap_agree": sum(r["final"] == r["snap"]["choice"] for r in confident) / len(confident) if confident else None,
    }


def next_phase(led: Ledger, st: dict, args) -> str:
    if st["window"] < 300 or st["snap_confident"] < 50:
        return led.phase
    if led.phase == "A" and st["new_rate"] <= args.switch_at and st["snap_agree"] >= 0.95:
        return "B"
    if led.phase == "B" and st["snap_agree"] < 0.9:
        return "A"
    return led.phase


def worker_model(worker: str | None) -> str:
    """The model behind an inbox decision: workers from tools/sub_inbox.py name it (codex:gpt-6.1-terra@high w1);
    the earlier waves were Claude Haiku subagents."""
    w = str(worker or "")
    if ":" in w.split(" ")[0]:
        model = w.split(" ")[0].split(":", 1)[1].split("@")[0]
        return {"claude-haiku-5-5": "Claude Haiku 5.5", "gpt-6.1-terra": "GPT-6.1-Terra",
                "gpt-6.2-sol": "GPT-6.2-Sol"}.get(model, model)
    return "Claude Haiku"


def inbox_text(recs: list[dict]) -> str:
    by_model = collections.Counter(worker_model(r.get("worker")) for r in recs if r["stage"] in ("haiku", "inbox"))
    return ", ".join(f"{n:,} decided by {m}" for m, n in by_model.most_common()) or "0 decided by other models"


def write_progress(led: Ledger, st: dict, total: int, started: dt.datetime, done_at_start: int, args, note: str = "") -> None:
    recs = led.records
    done = len({r["ghsa"] for r in recs if r["stage"] != "error"})
    hours = max((now() - started).total_seconds() / 3600, 1e-6)
    rate = (done - done_at_start) / hours
    tin = sum((r.get("savant") or {}).get("tokens_in") or 0 for r in recs)
    tout = sum((r.get("savant") or {}).get("tokens_out") or 0 for r in recs)
    new_entries = [e for e in led.entries if e["id"].startswith("N")]
    stages = collections.Counter(r["stage"] for r in recs)
    succeeded = {r["ghsa"] for r in recs if r["stage"] != "error"}
    stages["error"] = len({r["ghsa"] for r in recs if r["stage"] == "error"} - succeeded)  # still unresolved
    pct = lambda x: "n/a" if x is None else f"{100 * x:.0f}%"  # noqa: E731
    lines = [
        "# Ledger build progress", "",
        f"Updated {now():%Y-%m-%d %H:%M} UTC, round {led.round}, phase {led.phase} "
        f"({'Savant decides every advisory' if led.phase == 'A' else 'Snap settles its confident matches'}). {note}".strip(), "",
        f"- Advisories done: {done:,} of {total:,} ({100 * done / max(total, 1):.1f}%), "
        f"{rate:,.0f} per hour this run" + (f", about {(total - done) / rate:,.0f} hours to go" if rate > 0 else ""),
        f"- Registry: {len(led.entries) - len(new_entries)} starting entries + {len(new_entries):,} new",
        f"- Outcomes: {stages['savant']:,} decided by Savant, {stages['snap']:,} settled by Snap, "
        f"{inbox_text(recs)}, {stages['unclear'] + stages['haiku-unclear'] + stages['inbox-unclear']:,} too vague, "
        f"{stages['error']:,} failed (retried on the next start)",
        f"- Last {st['window']} advisories Savant decided: {pct(st['new_rate'])} needed a new entry; "
        f"Savant agreed with {pct(st['snap_agree'])} of the last {st['snap_confident']} confident Snap matches it also decided",
        f"- Savant tokens: {tin / 1e6:,.1f}M in, {tout / 1e6:,.1f}M out "
        f"(${tin / 1e6 * 0.10 + tout / 1e6 * 0.50:,.2f} at list price; SubQ lists it as free until December 13)",
        f"- Stops at {args.until} UTC, or when a file named STOP is created in this folder", "",
        "## Most-used entries", "",
    ]
    for e in [e for e in sorted(led.entries, key=lambda e: -(e.get("count") or 0)) if e.get("count")][:20]:
        lines.append(f"- {e['id']} ({e.get('count') or 0}): {one_line(e['name'])}")
    lines += ["", "## Newest entries", ""]
    for e in new_entries[-15:][::-1]:
        parent = f" (under {e['parent']})" if e.get("parent") else ""
        lines.append(f"- {e['id']}{parent} **{one_line(e['name'])}**: {one_line(e['mechanism'])}")
    (led.path / "progress.md").write_text("\n".join(lines) + "\n")
    (led.path / "state.json").write_text(json.dumps({"phase": led.phase, "round": led.round, **st}, indent=1))


def push(led: Ledger, rnd: int, branch: str) -> None:
    """Commit the ledger folder and push it, if the folder is inside a git clone."""
    def git(*cmd):
        return subprocess.run(["git", "-C", str(led.path), *cmd], capture_output=True, text=True, timeout=600)

    if git("rev-parse", "--is-inside-work-tree").returncode != 0:
        return
    git("add", "-A", ".")
    if git("diff", "--cached", "--quiet").returncode == 0:
        return  # nothing new since the last push
    git("commit", "-qm", f"Ledger round {rnd}\n\n{ATTRIBUTION}")
    out = git("-c", "push.negotiate=true", "push", "-q", "-u", "origin", branch)
    if out.returncode != 0:  # the next push sends everything since
        print(f"{now():%H:%M} push failed: {out.stderr.strip()[-300:]}", flush=True)
        if any(w in out.stderr for w in ("rejected", "fetch first", "non-fast-forward")):
            # another build pushed first: stop after this round rather than write a second, diverging ledger
            (led.path / "STOP").write_text("Another build pushed to the branch first.\n")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", required=True, help="comma-separated folders of advisory JSON files, worked on in that order")
    ap.add_argument("--ledger", default=str(pathlib.Path(__file__).resolve().parent.parent / "ledger"))
    ap.add_argument("--effort", default="max", choices=["low", "high", "max"], help="Savant's reasoning effort")
    ap.add_argument("--round", type=int, default=200,
                    help="advisories per round; a round waits for its slowest answer, so bigger rounds idle less")
    ap.add_argument("--workers", type=int, default=10, help="parallel Savant calls (SubQ allows 10)")
    ap.add_argument("--skip-at", type=float, default=0.85, help="Snap confidence that settles a match in phase B")
    ap.add_argument("--switch-at", type=float, default=0.30, help="new-entry rate at or below which phase B may start")
    ap.add_argument("--audit", type=float, default=0.10, help="share of Snap's confident matches Savant still checks in phase B")
    ap.add_argument("--min-details", type=int, default=300, help="skip advisories with shorter details")
    ap.add_argument("--until", default="2026-12-12T23:00:00+00:00", help="stop starting rounds after this time")
    ap.add_argument("--limit", type=int, default=0, help="stop after this many advisories (0 = no limit)")
    ap.add_argument("--push-every", type=int, default=1, help="rounds between git pushes, if the ledger is in a git clone")
    ap.add_argument("--branch", default="main", help="branch the ledger is pushed to")
    ap.add_argument("--inbox", default="/workspace/haiku/inbox", help="folder where other workers leave decisions")
    args = ap.parse_args()

    led = Ledger(pathlib.Path(args.ledger))
    corpus = load_corpus(args.corpus, args.min_details)
    done = led.done_ids()
    pending = [f for f in corpus if f["id"] not in done]
    if args.limit:
        pending = pending[: args.limit]
    until = dt.datetime.fromisoformat(args.until)
    started, done_at_start, bad_rounds = now(), len(done), 0
    print(f"{len(corpus):,} advisories, {len(done):,} done, {len(pending):,} to go; resuming after round {led.round}", flush=True)
    corpus_by_id = {f["id"]: f for f in corpus}

    # after a restart mid-round, finish that round before importing: an import saves a round, and that would
    # discard the answers already journaled for the interrupted one
    resume_first = bool(Journal(led).saved)
    while pending:
        imported = None if resume_first else import_inbox(led, pathlib.Path(args.inbox), corpus_by_id)
        resume_first = False
        if imported:
            done = led.done_ids()
            pending = [f for f in pending if f["id"] not in done]
            c = collections.Counter(r["stage"] for r in imported)
            print(f"{now():%H:%M} round {led.round}: imported {dict(c)} from the inbox; registry {len(led.entries)}", flush=True)
            write_progress(led, window_stats(led, args), len(corpus), started, done_at_start, args)
            if args.push_every:
                push(led, led.round, args.branch)  # don't leave the import unpushed for a whole Savant round
            if not pending:
                note = "Finished: every advisory is done."
                break
        if (led.path / "STOP").exists():
            note = "Stopped: STOP file found."
            break
        if now() >= until:
            note = "Stopped: reached the --until time."
            break
        batch, rnd = pending[: args.round], led.round + 1
        recs, new_entries, failed, timing = run_round(led, rnd, batch, args)
        if failed > 0.5:
            # a mostly failed round isn't saved; wait and try the same batch again
            bad_rounds += 1
            errs = collections.Counter(((r.get("savant") or {}).get("error") or "")[:80] for r in recs if r["stage"] == "error")
            print(f"{now():%H:%M} round {rnd}: {failed:.0%} failed {dict(errs.most_common(3))} ({timing})", flush=True)
            if bad_rounds >= 6:
                note = f"Stopped: six failed rounds in a row; last errors: {dict(errs.most_common(3))}"
                break
            write_progress(led, window_stats(led, args), len(corpus), started, done_at_start, args,
                           f"Waiting after {bad_rounds} failed round(s) in a row: {dict(errs.most_common(2))}")
            time.sleep(900)
            continue
        bad_rounds = 0
        apply(led, recs, new_entries)
        led.commit(rnd, recs)
        pending = pending[len(batch):]
        st = window_stats(led, args)
        led.phase = next_phase(led, st, args)
        write_progress(led, st, len(corpus), started, done_at_start, args)
        if args.push_every and rnd % args.push_every == 0:
            push(led, rnd, args.branch)
        c = collections.Counter(r["stage"] for r in recs)
        print(f"{now():%H:%M} round {rnd}: {dict(c)}; registry {len(led.entries)}; phase {led.phase} ({timing})", flush=True)
    else:
        note = "Finished: every advisory is done."
    write_progress(led, window_stats(led, args), len(corpus), started, done_at_start, args, note)
    push(led, led.round, args.branch)
    print(note, flush=True)
    if note.startswith("Stopped: six failed rounds"):
        sys.exit(1)  # so a run on GitHub Actions shows as failed


if __name__ == "__main__":
    main()
