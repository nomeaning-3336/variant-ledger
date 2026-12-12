"""Would a retrieved shortlist have contained the entry Savant chose?

The build shows Savant the whole registry instead of a shortlist retrieved by similarity. This script measures what
a shortlist would have missed, from the build's own log: for every advisory that Savant matched to an existing
entry while it could see the whole registry, it ranks the entries that existed at the time by text similarity to
the advisory (TF-IDF cosine over each entry's name and mechanism, the same text Savant is shown) and reports how
often the entry Savant chose falls outside the top k. It makes no API calls and needs nothing beyond Python.

Two shortlists are reported: the top k alone, and the top k plus the hand-written starting entries (ids M...),
which a careful retrieval setup would always include because they are broad classes that match few words.

This is lexical similarity, not an embedding model; an embedding retriever would likely do better.

Usage: python -I -X utf8 tools/retrieval_check.py --corpus <advisory folders, as for ingest.py> [--ledger ledger]
"""

import argparse
import collections
import importlib.util
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("ingest", HERE / "ingest.py")
ingest = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ingest)

CAPPED_ROUNDS = {74, 75}  # rounds whose Savant calls saw a 3,000-entry shortlist, not the whole registry
KS = (10, 20, 50, 100, 200, 500, 1000)


def words(s: str) -> list[str]:
    return re.findall(r"[a-z][a-z0-9_]+", s.lower())


def weigh(tokens: list[str], idf: dict) -> dict:
    w = {t: (1 + math.log(n)) * idf[t] for t, n in collections.Counter(tokens).items() if t in idf}
    norm = math.sqrt(sum(v * v for v in w.values())) or 1.0
    return {t: v / norm for t, v in w.items()}


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--corpus", required=True, help="comma-separated folders of advisory JSON files")
    ap.add_argument("--ledger", default=str(HERE.parent / "ledger"))
    ap.add_argument("--min-details", type=int, default=300)
    args = ap.parse_args(argv)

    ledger = pathlib.Path(args.ledger)
    entries = json.loads((ledger / "registry.json").read_text(encoding="utf-8"))["entries"]
    pos = {e["id"]: k for k, e in enumerate(entries)}
    born = [e.get("created_round") or 0 for e in entries]
    base = [e["id"].startswith("M") for e in entries]

    docs = [words(e["name"] + " " + e["mechanism"]) for e in entries]
    df = collections.Counter(t for d in docs for t in set(d))
    idf = {t: math.log(1 + len(docs) / n) for t, n in df.items()}
    postings = collections.defaultdict(list)  # word -> [(entry index, weight)]
    for k, d in enumerate(docs):
        for t, v in weigh(d, idf).items():
            postings[t].append((k, v))

    text = {a["id"]: a["text"] for a in ingest.load_corpus(args.corpus, args.min_details)}
    ranks, ranks_base, to_base, sizes = [], [], 0, []
    with open(ledger / "log.jsonl", encoding="utf-8") as f:
        for line in f:
            r = json.loads(line)
            if (r["stage"] != "savant" or (r.get("savant") or {}).get("decision") != "existing"
                    or r["round"] in CAPPED_ROUNDS or r["ghsa"] not in text or r["final"] not in pos):
                continue
            target = pos[r["final"]]
            if born[target] >= r["round"]:
                continue
            score = [0.0] * len(entries)
            for t, qv in weigh(words(text[r["ghsa"]]), idf).items():
                for k, v in postings[t]:
                    score[k] += qv * v
            seen = [k for k in range(len(entries)) if born[k] < r["round"]]
            ranks.append(1 + sum(score[k] > score[target] for k in seen))
            sizes.append(len(seen))
            if base[target]:
                to_base += 1
                ranks_base.append(0)
            else:
                ranks_base.append(1 + sum(score[k] > score[target] for k in seen if not base[k]))

    n = len(ranks)
    if not n:
        raise SystemExit("No advisory in the corpus was matched by Savant to an existing entry.")
    ranks.sort()
    print(f"{n:,} advisories that Savant matched to an existing entry with the whole registry in its prompt")
    print(f"Registry size when decided: median {sorted(sizes)[n // 2]:,} entries")
    print(f"Rank of the chosen entry by text similarity: median {ranks[n // 2]}, "
          f"90th percentile {ranks[int(n * 0.9)]}; {to_base / n:.0%} of matches were to a starting entry")
    print("\n  shortlist    chosen entry missing    missing with the starting entries always included")
    for k in KS:
        plain = sum(x > k for x in ranks) / n
        with_base = sum(x > k for x in ranks_base) / n
        print(f"  top {k:>5}    {plain:>19.1%}    {with_base:>19.1%}")


if __name__ == "__main__":
    main()
