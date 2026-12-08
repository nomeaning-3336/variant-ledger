# Benchmark

100 public, already-fixed bugs (`cases.yaml`), each labelled with the starting entry it belongs to, or "new" when
none of the 24 starting entries fits. It measures how well a model maps a bug write-up to the right entry and
spots new mechanisms. It was used to choose the models that build the ledger.

| Model | Correct |
|---|---|
| Snap 1.3 at confidence 0.85 or more, Particle-1 for the rest | 98/100 |
| Particle-1 | 97/100 |
| Savant 1.4, max reasoning effort | 95/100 |
| Savant 1.4, high reasoning effort | 93/100 |
| Snap 1.3 alone | 91/100 |

Other models ran only the first 50 cases; `results/grade100.md` has every model, and `results/combo.md` the
routing comparison. The labels are one annotator's, and several are borderline.

- `run.py`: sends cases to models on OpenRouter or SubQ (`--models`, `--cases`), saving answers in `results/`.
- `snap.py`: classifies every case with SubQ Snap's Decisions API.
- `grade.py`: scores every saved answer. `combo.py`: compares ways of splitting work between Snap and a second model.
- `haiku_prompt_*.txt`: the prompts given to Claude Haiku subagents for the first 50 cases.

The scripts send placeholder API keys, which the session's network proxy replaced with real ones.
