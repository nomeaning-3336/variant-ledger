# Variant Ledger

Variant Ledger groups public security reports by the underlying cause they describe, rather than by product or vendor. The **14 December 2026** snapshot covers **33,448 reports and advisories** across two sources.

[Snapshot report](ledger/progress.md) · [Benchmark](bench/README.md) · [Consolidation report](ledger/consolidation.md)

## Coverage

| Source | Mapped to an entry | Too vague to classify | Total |
| :--- | ---: | ---: | ---: |
| HackerOne disclosed reports | 6,943 | 166 | 7,109 |
| GitHub-reviewed advisories | 25,256 | 1,083 | 26,339 |
| **Total** | **32,199** | **1,249** | **33,448** |

The registry started with 24 hand-written categories. SubQ Savant and other models proposed another 5,126, bringing the published total to **5,150 entries**.

> [!NOTE]
> Model-generated entries are unreviewed candidates. A mapping can be wrong, and several entries may describe the same cause. These counts describe the selected reports, not how common a problem is in software generally.

## How often do reports share an entry?

Just **38 entries** account for **30.2%** of mapped reports. At the other end, **2,252 entries** have a single report each.

![Share of populated entries and mapped reports, grouped by the number of reports per entry. The table in the snapshot report gives the exact counts.](.github/distribution.svg)

[View the underlying counts](ledger/progress.md#distribution) and how the snapshot was assembled.

## Files

| File | Contents |
| :--- | :--- |
| [Registry](ledger/registry.json) | Entries, parent relationships, counts and example source IDs. |
| [Decision log](ledger/log.jsonl) | One JSON record per attempt, including unsuccessful attempts that were later retried. |
| [Change log](ledger/merges.jsonl) | Three merges and three changes to parent relationships applied in round 144. |
| [Benchmark](bench/README.md) | Scores on 100 labelled cases using only the 24 starting entries. |

The snapshot is static. Reading it requires no API key or build. The scripts in [tools](tools/) document how it was produced. Some contact paid services, change files or push commits. The SubQ batch and import scripts require an explicit `SUBQ_API_KEY` rather than reading a local agent profile.

## Sources and attribution

- **[HackerOne disclosed reports](https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports)** — published by HackerOne under its [Terms and Conditions](https://www.hackerone.com/terms). The ledger retains report numbers and derived classifications, not the original report bodies.
- **[GitHub Advisory Database](https://github.com/github/advisory-database)** — GitHub and contributors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The ledger filters the reviewed advisories and groups them into derived categories.

Found a data error? [Open an issue](https://github.com/nomeaning-3336/variant-ledger/issues/new) with the public record ID, the proposed correction and a public reference. Please leave out private reports and credentials.
