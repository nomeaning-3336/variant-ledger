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
- `tools/`: the build. `tools/start.sh` starts or resumes it; `touch ledger/STOP` stops it after the current round.
  It pushes to this branch after every round. Savant works from the start of the queue; Claude Haiku subagents can
  take batches from the end (`tools/haiku_batches.py`, following `tools/haiku_instructions.md`), and the build folds
  their answers in at the start of its next round.

The new entries are candidates written by a model and haven't been reviewed. Entries written in different rounds
can still duplicate each other.

Source: [GitHub Advisory Database](https://github.com/github/advisory-database), reviewed advisories, licensed
under CC-BY 4.0.
