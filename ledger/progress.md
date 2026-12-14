# Snapshot report

[Variant Ledger](../README.md) · Round 144 · 14 December 2026, 08:43 UTC

All **33,448** source records have a final outcome. Of those, **32,199** map to an entry and **1,249** lacked enough detail to classify. No failed attempts remain unresolved. These are counts of decisions, not a measure of accuracy.

## Distribution

The [registry](registry.json) contains 5,150 entries. The chart on the project page uses the 5,149 entries with at least one mapping. One of the 24 hand-written starting entries has none.

| Reports per entry | Populated entries | Share of entries | Mapped reports | Share of reports |
| :--- | ---: | ---: | ---: | ---: |
| 1 | 2,252 | 43.7% | 2,252 | 7.0% |
| 2–9 | 2,354 | 45.7% | 8,500 | 26.4% |
| 10–99 | 505 | 9.8% | 11,726 | 36.4% |
| 100 or more | 38 | 0.7% | 9,721 | 30.2% |
| **Total** | **5,149** | **100%** | **32,199** | **100%** |

Shares are rounded independently. Each source ID counts once. Two sources can describe the same incident, so the total is not a count of distinct vulnerabilities.

## What the snapshot includes

- **HackerOne:** 7,109 of 12,618 disclosed reports. The selection required a resolved report with no original-report reference and at least 300 characters of write-up.
- **GitHub:** 26,339 of 38,399 reviewed advisory files. The selection excluded withdrawn advisories and required at least 300 characters of detail.

These are historical source snapshots. Neither selection represents all disclosures, private submissions or CVEs. See [source attribution](../README.md#sources-and-attribution).

## Decision history

| Rounds | Mapped | Too vague | Total |
| :--- | ---: | ---: | ---: |
| 1–92 · Initial build | 17,117 | 551 | 17,668 |
| 93–144 · Batched imports | 15,082 | 698 | 15,780 |
| **All rounds** | **32,199** | **1,249** | **33,448** |

The initial build used SubQ Savant and Snap, with additional decisions from Claude Haiku and GPT workers. Starting in round 34, Snap could settle high-confidence matches. Savant agreed in 85 of the 91 audited cases. This measures agreement between models, not agreement with a human reviewer.

After round 92, Savant processed groups of reports against a shared registry snapshot. The final [state file](state.json) retains the earlier routing statistics. They describe the original pipeline, not the later imports. The log does not include token usage for every batch, so it cannot establish a full-run cost.

### Reading the files

- The [decision log](log.jsonl) has **33,704 lines**: 33,448 terminal outcomes plus 256 failed attempts. The `ghsa` field holds either a `GHSA-` or `H1-` source ID. A null `final` can mean a failed attempt or an unclear result; `stage` distinguishes the two.
- In the registry, `M` identifies a hand-written entry and `N` a model-generated candidate. `count` is the number of assigned records; `examples` lists at most five of their IDs. `parent` is a broader category, not an additional assignment.
- The [consolidation report](consolidation.md) describes the 5,135 entries available in round 142. The last two rounds added 18 entries. The [change log](merges.jsonl) records the three retired IDs and three parent changes, leaving **5,150 entries**. The report did not cover those last 18 additions.

## Limits of the evaluation

The [100-case benchmark](../bench/README.md) tested decisions against the 24 starting entries. It did not evaluate the full registry or the accuracy of batched decisions.

An earlier comparison ranked entries by text similarity (TF-IDF) for 2,000 GitHub advisories that Savant had assigned to existing entries. The chosen entry fell outside the top 50 in 35% of cases, the top 200 in 19%, and the top 1,000 in 5%. The 24 starting entries were always included. These figures compare a lexical ranking with Savant's choices, not with independently verified labels.
