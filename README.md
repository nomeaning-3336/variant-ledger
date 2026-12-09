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
  the build folds their answers in at the start of its next round.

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
