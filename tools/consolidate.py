"""Whole-registry consolidation: one Savant request that reads every registry entry in full and finds the ones
that describe the same mechanism.

Each build round merges only the entries written in that round, so two rounds can each write the same mechanism
under different words, and nothing during the build compares them. Finding those pairs needs every entry side by
side: a duplicate can sit anywhere in the registry, share no CWE with its twin, and use none of its words. This
script sends the whole registry, every field of every entry except the instance lists, in one request (about 1.2M
input tokens at 2,900 entries, inside Savant's 4M context) and asks for:
  - groups of entries that describe the same root mechanism at the same level of detail, with the one to keep;
  - entries whose "parent" should be a different, broader entry.

It only reports; it never changes the registry. Output, next to the registry:
  consolidation.json  the answer, checked (unknown ids dropped, overlapping groups joined, parent cycles refused)
  consolidation.md    a readable report, including how many groups a chunked or CWE-filtered approach would miss

As in ingest.py, the registry's instance lists are never sent, because some reference findings that are not public.

Usage: python -I tools/consolidate.py [--ledger ledger] [--effort high] [--dry-run]
Needs SUBQ_API_KEY in the environment (or a proxy that adds it), like ingest.py. Savant allows 10 calls at once,
so run it with the build paused or started with --workers 9.
"""

import argparse
import collections
import datetime as dt
import importlib.util
import json
import pathlib
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest)

CHARS_PER_TOKEN = 5.3  # measured on this build: a 1.53M-character registry index came back as 288.7k prompt tokens
MAX_TOKENS_IN = 3_800_000  # Savant's context is 4M; leave room for the answer
FIELDS = ("parent", "name", "domains", "cwes", "mechanism", "preconditions", "attacker", "check", "proof", "count")

PROMPT = """Below is an entire registry of reusable vulnerability mechanisms: {n} entries. Each entry should describe
one root mechanism in target-independent terms. The entries were written in parallel, by separate calls, over
{rounds} rounds; each round merged only its own new entries, so the same mechanism may appear more than once under
different words, different CWEs or a different parent, anywhere in the list.

Read every entry, then report:

1. "duplicates": groups of entries that describe the same root mechanism at the same level of detail, so a tester
   would check for them in exactly the same way. A child entry (one that names a distinct way its parent's mechanism
   arises) is NOT a duplicate of its parent, and two children of one parent are duplicates only if they describe the
   same way. Different products, languages or kinds of data are not a difference. For each group give "keep": the
   entry that states the mechanism best (prefer the higher count when they are equally clear).
2. "reparent": entries whose parent is missing or wrong, where another existing entry is clearly the broader
   mechanism they are a specific way of. Only clear cases.

Use only ids that appear below. Keep each "why" under 20 words. Reply with one JSON object and nothing else:
{{"duplicates": [{{"ids": ["<id>", "<id>", ...], "keep": "<id>", "why": "..."}}],
  "reparent": [{{"id": "<id>", "parent": "<id>", "why": "..."}}]}}

Registry ({n} entries, one JSON object per line):
{listing}"""


def entry_line(e: dict) -> str:
    return json.dumps({"id": e["id"], **{k: e[k] for k in FIELDS if e.get(k) not in (None, [], "")}},
                      ensure_ascii=False)


def ask(prompt: str, effort: str, max_tokens: int, timeout: int) -> dict:
    """One Savant request. A request that runs out of room while reasoning is tried once more with less reasoning,
    as ingest.py does."""
    body = {"model": ingest.SAVANT_MODEL, "reasoning_effort": effort, "max_tokens": max_tokens,
            "messages": [{"role": "user", "content": prompt}]}
    start, tokens_in, tokens_out = time.time(), 0, 0
    for attempt in range(1, 3):
        resp = ingest.post("/chat/completions", body, timeout=timeout, retry_timeouts=False,
                           deadline=time.time() + timeout * 2)
        usage = resp.get("usage") or {}
        tokens_in += usage.get("prompt_tokens") or 0
        tokens_out += usage.get("completion_tokens") or 0
        choice = resp["choices"][0]
        text = choice["message"].get("content") or ""
        try:
            return {"answer": ingest.extract_json(text), "tokens_in": tokens_in, "tokens_out": tokens_out,
                    "prompt_tokens": usage.get("prompt_tokens") or 0, "attempts": attempt,
                    "effort": body["reasoning_effort"], "seconds": round(time.time() - start, 1)}
        except ValueError:
            if choice.get("finish_reason") != "length" or body["reasoning_effort"] == "low":
                raise RuntimeError(f"no JSON in the answer: {text[:300]!r}") from None
            body["reasoning_effort"] = "high" if body["reasoning_effort"] == "max" else "low"
    raise RuntimeError("the answer ran out of room twice")


def check(answer: dict, by_id: dict) -> dict:
    """Keep only what refers to real entries and can be applied: join groups that share an entry, make sure each
    group's keep is one of its members, and refuse re-parentings that would create a cycle."""
    dropped = collections.Counter()
    parent_of = {}  # union-find over entry ids

    def find(x):
        while parent_of.setdefault(x, x) != x:
            parent_of[x] = parent_of[parent_of[x]]
            x = parent_of[x]
        return x

    whys, keeps = collections.defaultdict(list), {}
    for g in answer.get("duplicates") or []:
        ids = [i for i in dict.fromkeys(g.get("ids") or []) if i in by_id]
        dropped["unknown ids in groups"] += len(set(g.get("ids") or [])) - len(ids)
        if len(ids) < 2:
            dropped["groups with fewer than two real entries"] += 1
            continue
        for i in ids[1:]:
            parent_of[find(i)] = find(ids[0])
        whys[ids[0]].append(str(g.get("why") or ""))
        if g.get("keep") in ids:
            keeps[ids[0]] = g["keep"]

    members = collections.defaultdict(list)
    for i in list(parent_of):
        members[find(i)].append(i)
    groups = []
    for root, ids in members.items():
        ids.sort(key=lambda i: (i[0] != "M", int(i[1:])))
        firsts = [f for f in whys if find(f) == root]
        keep = next((keeps[f] for f in firsts if f in keeps), None)
        if keep is None:
            keep = max(ids, key=lambda i: (by_id[i].get("count") or 0, -int(i[1:])))
            dropped["groups whose keep was not a member (picked the most used)"] += bool(firsts)
        groups.append({"ids": ids, "keep": keep, "why": "; ".join(w for f in firsts for w in whys[f] if w)})
    groups.sort(key=lambda g: (-len(g["ids"]), g["ids"]))

    parents = {i: e.get("parent") for i, e in by_id.items()}
    reparent = []
    for r in answer.get("reparent") or []:
        i, p = r.get("id"), r.get("parent")
        if i not in by_id or p not in by_id or i == p or parents.get(i) == p:
            dropped["re-parentings that name unknown ids or change nothing"] += 1
            continue
        x, seen = p, set()
        while x and x not in seen:  # would p end up under i?
            seen.add(x)
            x = parents.get(x)
        if i in seen:
            dropped["re-parentings that would create a cycle"] += 1
            continue
        parents[i] = p
        reparent.append({"id": i, "from": by_id[i].get("parent"), "parent": p, "why": str(r.get("why") or "")})
    return {"duplicates": groups, "reparent": reparent, "dropped": {k: v for k, v in dropped.items() if v}}


def blind_spots(groups: list[dict], entries: list[dict], chunk_tokens: int) -> dict:
    """How many duplicate groups a smaller-context approach could not have found in one look: groups whose members
    fall in different chunks when the registry is cut, in order, into pieces of chunk_tokens; and groups whose
    members share no CWE, so a CWE-filtered shortlist (what ingest.py falls back to past SAVANT_INDEX entries) would
    never put them side by side."""
    chunk_of, used, chunk = {}, 0, 0
    for e in entries:
        size = len(entry_line(e)) / CHARS_PER_TOKEN
        if used and used + size > chunk_tokens:
            chunk, used = chunk + 1, 0
        chunk_of[e["id"]] = chunk
        used += size
    by_id = {e["id"]: e for e in entries}
    split = sum(len({chunk_of[i] for i in g["ids"]}) > 1 for g in groups)
    no_shared_cwe = sum(not set.intersection(*(set(by_id[i].get("cwes") or []) for i in g["ids"])) for g in groups)
    rounds = sum(len({by_id[i].get("created_round") for i in g["ids"]}) > 1 for g in groups)
    return {"chunks": chunk + 1, "chunk_tokens": chunk_tokens, "groups_split_across_chunks": split,
            "groups_with_no_shared_cwe": no_shared_cwe, "groups_spanning_rounds": rounds}


def report(meta: dict, checked: dict, blind: dict, by_id: dict) -> str:
    groups, rep = checked["duplicates"], checked["reparent"]
    redundant = sum(len(g["ids"]) - 1 for g in groups)
    pct = lambda n: f"{n} ({n / len(groups):.0%})" if groups else "0"  # noqa: E731
    name = lambda i: ingest.one_line(by_id[i]["name"])  # noqa: E731
    lines = [
        "# Whole-registry consolidation", "",
        f"Run {meta['when']} by `tools/consolidate.py`: one Savant request (`{ingest.SAVANT_MODEL}`, "
        f"{meta['effort']} reasoning) that read all {meta['entries']:,} entries in full.", "",
        f"- Request: {meta['prompt_tokens']:,} input tokens in one prompt, {meta['tokens_out']:,} output tokens, "
        f"{meta['seconds'] / 60:.1f} minutes"
        + (f" ({meta['attempts']} attempts, {meta['tokens_in']:,} input tokens in all)" if meta["attempts"] > 1 else ""),
        f"- Duplicate groups: {len(groups):,}, covering {sum(len(g['ids']) for g in groups):,} entries; merging them "
        f"would retire {redundant:,} entries ({redundant / meta['entries']:.1%} of the registry)",
        f"- Re-parentings suggested: {len(rep):,}",
        f"- Groups whose entries were written in different rounds: {pct(blind['groups_spanning_rounds'])}",
        f"- Groups a chunked approach would miss: {pct(blind['groups_split_across_chunks'])} have entries in "
        f"different pieces when the registry is cut, in order, into {blind['chunks']} pieces of "
        f"{blind['chunk_tokens'] // 1000}k tokens",
        f"- Groups a CWE-filtered shortlist would miss: {pct(blind['groups_with_no_shared_cwe'])} share no CWE",
    ]
    if checked["dropped"]:
        lines.append("- Left out of the answer as unusable: " + ", ".join(f"{v} {k}" for k, v in checked["dropped"].items()))
    lines += ["", "Nothing was changed: these are suggestions for review, like the entries themselves.", "",
              "## Duplicate groups", ""]
    for g in groups:
        rest = ", ".join(f"{i} {name(i)}" for i in g["ids"] if i != g["keep"])
        lines.append(f"- **{g['keep']} {name(g['keep'])}** ← {rest}" + (f". {g['why']}" if g["why"] else ""))
    lines += ["", "## Re-parentings", ""]
    for r in rep:
        lines.append(f"- {r['id']} {name(r['id'])}: under {r['parent']} {name(r['parent'])} "
                     f"(was {r['from'] or 'none'})" + (f". {r['why']}" if r["why"] else ""))
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--effort", default="high", choices=["low", "high", "max"], help="Savant's reasoning effort")
    ap.add_argument("--max-tokens", type=int, default=64000, help="room for the answer, reasoning included")
    ap.add_argument("--timeout", type=int, default=3600, help="seconds to wait for the answer")
    ap.add_argument("--chunk-tokens", type=int, default=200_000,
                    help="context size of the smaller-model comparison in the report")
    ap.add_argument("--dry-run", action="store_true", help="write the prompt and its size, send nothing")
    args = ap.parse_args(argv)

    ledger = pathlib.Path(args.ledger)
    reg = json.loads((ledger / "registry.json").read_text(encoding="utf-8"))
    entries = reg["entries"]
    by_id = {e["id"]: e for e in entries}
    prompt = PROMPT.format(n=len(entries), rounds=reg.get("round", "?"),
                           listing="\n".join(entry_line(e) for e in entries))
    estimate = round(len(prompt) / CHARS_PER_TOKEN)
    print(f"{len(entries):,} entries, {len(prompt):,} characters, about {estimate:,} input tokens", flush=True)
    if args.dry_run:
        (ledger / "consolidation_prompt.txt").write_text(prompt, encoding="utf-8")
        print(f"Prompt written to {ledger / 'consolidation_prompt.txt'}")
        return
    if estimate > MAX_TOKENS_IN:
        sys.exit(f"The registry no longer fits in one request (about {estimate:,} tokens); send fewer FIELDS.")

    when = dt.datetime.now(dt.timezone.utc)
    print(f"{when:%H:%M} asking Savant ({args.effort} reasoning); this can take a long time", flush=True)
    res = ask(prompt, args.effort, args.max_tokens, args.timeout)
    checked = check(res["answer"], by_id)
    blind = blind_spots(checked["duplicates"], entries, args.chunk_tokens)
    meta = {"when": f"{when:%Y-%m-%d %H:%M} UTC", "round": reg.get("round"), "entries": len(entries),
            "prompt_tokens": res["prompt_tokens"], "attempts": res["attempts"], "tokens_in": res["tokens_in"],
            "tokens_out": res["tokens_out"], "seconds": res["seconds"], "effort": res["effort"]}
    (ledger / "consolidation.json").write_text(json.dumps(
        {**meta, **blind, **checked, "raw": res["answer"]}, indent=1, ensure_ascii=False), encoding="utf-8")
    (ledger / "consolidation.md").write_text(report(meta, checked, blind, by_id), encoding="utf-8")
    print(f"{len(checked['duplicates'])} duplicate groups, {len(checked['reparent'])} re-parentings; "
          f"{res['prompt_tokens']:,} tokens in one prompt, {res['seconds'] / 60:.1f} min. "
          f"Report: {ledger / 'consolidation.md'}")


if __name__ == "__main__":
    main()
