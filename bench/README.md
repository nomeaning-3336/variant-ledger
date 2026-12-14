# Classification benchmark

[Variant Ledger](../README.md) · [Snapshot report](../ledger/progress.md)

The [100 cases](cases.yaml) describe publicly documented, fixed bugs. One annotator labelled **64** with an existing category and **36** as new relative to the 24 hand-written starting entries. Some cases accept more than one answer.

The benchmark measures classification against a small reference set. It does **not** measure the accuracy of the final 5,150-entry registry, the quality of generated descriptions or performance with a large context.

## Selected results

| Configuration | Correct out of 100 | Report |
| :--- | ---: | :--- |
| Snap 1.3 at confidence ≥ 0.85, Particle-1 otherwise | 98 | [Routing comparison](results/combo.md) |
| Particle-1 | 97 | [Model comparison](results/grade100.md) |
| Claude Haiku 5.5 | 97 | [Additional runs](results/grade_sub.md) |
| Savant 1.4, maximum effort | 95 | [Model comparison](results/grade100.md) |
| Savant 1.4, high effort | 93 | [Model comparison](results/grade100.md) |
| Snap 1.3 | 91 | [Model comparison](results/grade100.md) |

The routing threshold was chosen on cases 1–50. The 98/100 figure includes those cases. The [Particle](results/combo.md) and [Savant](results/combo_savant.md) comparisons also report cases 51–100 separately.

## Reading the results

- **Denominators matter.** Some models ran on [only the first 50 cases](results/grade50.md). The table above includes only configurations evaluated on all 100.
- **Accepted alternatives count.** The overall score includes accepted alternative labels. The “New detected” column counts only an explicit `new` response, so the columns need not sum to the overall score.
- **Costs and timings are historical.** They reflect the assumptions and conditions of those runs, not current prices or end-to-end build time.

The [results directory](results/) contains the saved responses and reports. The [archived first run](results/archive/) is separate from the main comparison. The benchmark scripts and original prompts are retained for provenance; reading the results does not require running them.
