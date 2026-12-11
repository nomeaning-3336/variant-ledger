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
  in one request and reports duplicate entries (see below).

## How it uses SubQ Savant

A registry like this is only useful if each mechanism is in it once. Whether an advisory needs a new entry depends
on every entry already written, and the same root bug is described in different words, CWEs and languages from one
product to the next, so a retrieved shortlist can miss the entry it belongs under, and a duplicate gets written. The
build doesn't retrieve: Savant reads the whole registry every time.

- **Every decision sees every entry.** Each Savant call (`tools/ingest.py`, `subq-savant-1.4`, max reasoning) gets
  one advisory and the name and mechanism of every registry entry: a 289k-token prompt at 2,938 entries, growing by
  about 100 tokens per new entry, with room for 20,000 entries. (The limit was 3,000 at first: for about two
  rounds after the registry passed it, rounds 74 and 75, Savant saw a CWE-ranked 3,000 of up to 3,096 entries.)
  Savant decides whether the advisory maps to an existing entry, needs a new one (possibly under a broader
  `parent`), or is too vague, and writes new entries in target-independent terms. Up to ten calls run in parallel,
  and one more Savant call per round merges new entries from that round that describe the same mechanism. Savant
  wrote 2,847 of the first 3,072 new entries.
- **Consolidation reads the whole registry in full, in one request.** Per-round merging can't catch the same
  mechanism written in two different rounds. `tools/consolidate.py` sends every field of every entry (about 1.2M
  tokens at 3,096 entries) in one request and asks for groups of duplicates and wrong parents. Its report,
  `ledger/consolidation.md`, also counts the groups a 200k-token model reading the registry in pieces, or a
  CWE-filtered shortlist, would have missed. It suggests; it doesn't change the registry.
- **Snap does the easy matches, and Savant checks it.** SubQ Snap 1.3 picks the closest of up to 2,400 entries in
  one Decisions API call, in under a second. At first Savant decides every advisory and Snap's answers are only
  recorded (phase A). Once fewer than 30% of advisories need a new entry and Savant agrees with 95% of Snap's
  confident matches (confidence 0.85 or more), the build lets Snap settle those (phase B); Savant still decides a
  10% sample of them and everything else, and the build goes back to phase A if agreement falls below 90%. The
  switch happened on its own at round 34; since then Savant has agreed with 71 of the 77 matches it audited.
- **Other models.** Claude Haiku and GPT workers running on the author's own subscriptions (`tools/sub_inbox.py`)
  took batches from the end of the queue. They see at most 3,000 entries, a CWE-ranked shortlist once the
  registry is larger; Savant still sees all of it.
- **The benchmark is not a long-context test.** `bench/` scores 100 already-fixed bugs against the 24 starting
  entries, a short prompt. It was used to check each model's judgment and to pick Snap's threshold; several models
  score close to Savant on it (Savant 1.4 at max effort: 95/100). What the build depends on is reading thousands of
  entries at once, which the benchmark doesn't test.

Counts are in `ledger/progress.md`, updated every round. At round 74 (December 11): 13,520 of 33,448 advisories,
3,072 new entries, 1.59B Savant input tokens ($178 at SubQ's list price; free during the preview).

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
