# variant-ledger

A registry of reusable vulnerability mechanisms ("variants"), built from public security advisories. Each entry
describes one root mechanism in target-independent terms, with preconditions, test steps and what a convincing
proof of concept looks like, so the same kind of bug can be looked for in unrelated products.

- `ledger/registry.json`: the entries. `M001` to `M024` are the hand-written starting set; `N` entries are written
  by the build. `parent` links a specific mechanism to a broader one; `count` and `examples` show which advisories
  map to each entry.
- `ledger/log.jsonl`: one line per advisory: what SubQ Snap picked, what SubQ Savant decided, and the entry it
  ended up under.
- `ledger/progress.md`: counts, rate, time left and the newest entries. The build's console log (`ledger/run.log`)
  stays on the machine running it.
- `bench/`: the 100-case benchmark used to choose the models; see `bench/README.md`.
- `tools/`: the build. `tools/start.sh` starts or resumes it on any machine; `touch ledger/STOP` stops it after the
  current round. It pushes to `main` after every round. Savant works from the start of the queue; Claude Haiku
  subagents can take batches from the end (`tools/haiku_batches.py`, following `tools/haiku_instructions.md`), and
  the build folds their answers in at the start of its next round. `tools/consolidate.py` reads the whole registry
  in one request and reports duplicate entries, and `tools/retrieval_check.py` measures what a retrieved shortlist
  would have missed (see below).

## How it uses SubQ Savant

A registry like this is only useful if each mechanism is in it once. Whether an advisory needs a new entry depends
on every entry already written, and the same root bug is described in different words, CWEs and languages from one
product to the next, so a retrieved shortlist can miss the entry it belongs under, and a duplicate gets written. The
build doesn't retrieve: Savant reads the whole registry every time.

How much a shortlist would miss can be measured from the build's own log (`tools/retrieval_check.py`, no API
calls). For 2,000 GitHub advisories that Savant matched to an existing entry, the entries that existed at the time
were ranked by text similarity to the advisory. The entry Savant chose was outside the 50 most similar 35% of the
time, outside the 200 most similar 19% of the time, and outside the 1,000 most similar 5% of the time, with the 24
starting entries always included. This is lexical (TF-IDF) similarity; an embedding retriever would likely miss less.

- **Every decision sees every entry.** Each Savant call (`tools/ingest.py`, `subq-savant-1.4`, max reasoning) gets
  one advisory and the name and mechanism of every registry entry: a 317k-token prompt at 3,142 entries, growing by
  about 100 tokens per new entry, with room for 20,000 entries. (The limit was 3,000 at first: for about two
  rounds after the registry passed it, rounds 74 and 75, Savant saw a CWE-ranked 3,000 of up to 3,096 entries.)
  Savant decides whether the advisory maps to an existing entry, needs a new one (possibly under a broader
  `parent`), or is too vague, and writes new entries in target-independent terms. Up to ten calls run in parallel,
  and one more Savant call per round merges new entries from that round that describe the same mechanism. Savant
  wrote 2,954 of the first 3,179 new entries.
- **Consolidation reads the whole registry in full, in one request.** Per-round merging can't catch the same
  mechanism written in two different rounds. `tools/consolidate.py` sends every field of every entry in one
  request and asks for groups of duplicates and wrong parents. The first run, at round 75, was a single
  1,334,942-token prompt over 3,142 entries and took 21 minutes (`ledger/consolidation.md`). It reported 7 groups
  of duplicates, 15 entries in all, each group written across different rounds, up to 41 rounds apart; 5 of the 7
  have members in different pieces when the registry is cut into 200k-token pieces, and 3 share no CWE. The 7 are a
  floor, not a count: a text-similarity check of the closest pairs of entries found three more plain duplicates
  that the pass didn't report (N01671/N02003, N00139/N00161, N00084/N01531). It suggests; it doesn't change the
  registry.
- **Snap does the easy matches, and Savant checks it.** SubQ Snap 1.3 picks the closest of up to 2,400 entries in
  one Decisions API call (a median of 6 seconds in this build, against a minute for a Savant call). At first Savant
  decides every advisory and Snap's answers are only recorded (phase A). Once fewer than 30% of advisories need a
  new entry and Savant agrees with 95% of Snap's confident matches (confidence 0.85 or more), the build lets Snap
  settle those (phase B); Savant still decides a 10% sample of them and everything else, and the build goes back to
  phase A if agreement falls below 90%. The switch happened on its own at round 34; since then Savant has agreed
  with 73 of the 79 matches it audited.
- **Other models.** Claude Haiku and GPT workers running on the author's own subscriptions (`tools/sub_inbox.py`)
  took batches from the end of the queue. They see at most 3,000 entries, a CWE-ranked shortlist once the
  registry is larger; Savant still sees all of it.
- **The benchmark is not a long-context test.** `bench/` scores 100 already-fixed bugs against the 24 starting
  entries, a short prompt. It was used to check each model's judgment and to pick Snap's threshold; several models
  score close to Savant on it (Savant 1.4 at max effort: 95/100). What the build depends on is reading thousands of
  entries at once, which the benchmark doesn't test.

Counts are in `ledger/progress.md`, updated every round. At round 144 (December 14) the corpus is finished: all 33,448
advisories decided, 5,150 entries (24 starting + 5,126 new), 1,249 too vague to identify. After round 92 the remainder
was worked by batched Savant calls (`tools/sav_batches.py`, about 20 advisories per call against the whole registry)
that the build imports from its inbox (`tools/import_inbox.py`), because one call per advisory cost about 405k input
tokens each at this registry size; a whole-registry duplicate check (`tools/consolidate.py`, applied with
`tools/apply_consolidation.py`) folded the entries that still described the same mechanism.

## Running on GitHub Actions

`.github/workflows/ledger.yml` runs the build on GitHub's machines, so it doesn't need anyone's computer or a Claude
session. A scheduled run starts every 30 minutes and waits while another is in progress, so runs follow each other.
Each run downloads the sources, resumes from the ledger in `main`, starts rounds for four and a half hours, finishes
the one in progress and pushes after every round. Before its first round it pushes an empty commit to claim `main`:
a build running anywhere else then has its next push rejected and stops after that round.

It needs a repository secret named `SUBQ_API_KEY` (Settings, Secrets and variables, Actions); without one, runs end
at once without doing anything. Runs stop after December 12, 23:00 UTC, when SubQ's free Savant period ends. Public
repositories get unlimited Actions minutes; a private one on the free plan gets 2,000 minutes a month, about six
runs. To start a run without waiting for the schedule, use Run workflow on the Actions tab.

The new entries are candidates written by a model and haven't been reviewed. Entries written in different rounds
can still duplicate each other.

Sources, worked on in this order:
- [HackerOne's disclosed reports](https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports): resolved,
  non-duplicate reports with a real write-up (7,109 of 12,618), published by HackerOne under its Terms of Service.
  The ledger keeps only the mechanisms derived from them and their report numbers (`H1-...`), not their text.
- [GitHub Advisory Database](https://github.com/github/advisory-database): reviewed advisories, licensed under
  CC-BY 4.0.
