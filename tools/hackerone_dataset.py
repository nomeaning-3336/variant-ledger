"""Turn HackerOne's disclosed-reports dataset into advisory-style JSON files that the build reads next to
GitHub's advisories.

Source: https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports (published by HackerOne under its
Terms of Service; its card lists vulnerability classification research among the intended uses). Keeps resolved
reports that aren't duplicates and have at least 300 characters of write-up, and drops reporter details. The
ledger keeps only the mechanisms derived from the reports and their numbers, never the reports' text.

Usage: python hackerone_dataset.py [--out /workspace/hackerone-dataset]
"""

import argparse
import json
import pathlib
import urllib.request

import pyarrow.parquet as pq

BASE = "https://huggingface.co/datasets/Hacker0x01/hackerone_disclosed_reports/resolve/main/data"
SPLITS = ("train", "test", "validation")
# HackerOne weakness names -> CWE ids, so entries from reports and from advisories share tags
CWE = {
    "Information Disclosure": "CWE-200", "Cross-site Scripting (XSS) - Generic": "CWE-79",
    "Cross-site Scripting (XSS) - Stored": "CWE-79", "Cross-site Scripting (XSS) - Reflected": "CWE-79",
    "Cross-site Scripting (XSS) - DOM": "CWE-79", "Violation of Secure Design Principles": "CWE-657",
    "Improper Access Control - Generic": "CWE-284", "Uncontrolled Resource Consumption": "CWE-400",
    "Improper Authentication - Generic": "CWE-287", "Cross-Site Request Forgery (CSRF)": "CWE-352",
    "Privilege Escalation": "CWE-269", "Memory Corruption - Generic": "CWE-119", "Code Injection": "CWE-94",
    "Business Logic Errors": "CWE-840", "Open Redirect": "CWE-601", "Path Traversal": "CWE-22",
    "Command Injection - Generic": "CWE-77", "SQL Injection": "CWE-89",
    "Insecure Direct Object Reference (IDOR)": "CWE-639", "Server-Side Request Forgery (SSRF)": "CWE-918",
    "Cryptographic Issues - Generic": "CWE-310", "Improper Restriction of Authentication Attempts": "CWE-307",
    "UI Redressing (Clickjacking)": "CWE-1021", "Buffer Over-read": "CWE-126", "Privacy Violation": "CWE-359",
    "OS Command Injection": "CWE-78", "Cleartext Storage of Sensitive Information": "CWE-312",
    "HTTP Request Smuggling": "CWE-444", "Deserialization of Untrusted Data": "CWE-502",
    "Improper Input Validation": "CWE-20", "Heap Overflow": "CWE-122", "Use After Free": "CWE-416",
    "Classic Buffer Overflow": "CWE-120", "Improper Authorization": "CWE-285",
    "Insecure Storage of Sensitive Information": "CWE-922", "Insufficiently Protected Credentials": "CWE-522",
    "Out-of-bounds Read": "CWE-125", "CRLF Injection": "CWE-93", "NULL Pointer Dereference": "CWE-476",
}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/workspace/hackerone-dataset")
    ap.add_argument("--min-text", type=int, default=300)
    args = ap.parse_args()
    out = pathlib.Path(args.out)
    raw, reports = out / "raw", out / "reports"
    raw.mkdir(parents=True, exist_ok=True)
    reports.mkdir(exist_ok=True)

    rows = []
    for split in SPLITS:
        path = raw / f"{split}.parquet"
        if not path.exists():
            urllib.request.urlretrieve(f"{BASE}/{split}-00000-of-00001.parquet", path)
        rows += pq.read_table(path, columns=["id", "title", "substate", "vulnerability_information", "weakness",
                                             "original_report_id", "structured_scope", "team"]).to_pylist()
    kept = 0
    for r in rows:
        text = (r["vulnerability_information"] or "").strip()
        if r["substate"] != "resolved" or r["original_report_id"] is not None or len(text) < args.min_text:
            continue
        weakness = (r["weakness"] or {}).get("name")
        tags = [t for t in (CWE.get(weakness), f"H1:{weakness}" if weakness else None) if t]
        program = ((r["team"] or {}).get("profile") or {}).get("name") or "a HackerOne program"
        asset = (r["structured_scope"] or {}).get("asset_type")
        where = f"Bug bounty report to {program}" + (f" (asset type: {asset})" if asset else "")
        doc = {"id": f"H1-{r['id']}", "summary": (r["title"] or "").strip(), "details": f"{where}.\n\n{text}",
               "database_specific": {"cwe_ids": tags, "severity": "bug bounty report"}}
        (reports / f"H1-{r['id']}.json").write_text(json.dumps(doc, ensure_ascii=False))
        kept += 1
    print(f"{len(rows):,} reports in the dataset, {kept:,} kept in {reports}")


if __name__ == "__main__":
    main()
