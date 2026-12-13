# Ledger build progress

Updated 2026-12-13 12:48 UTC, round 114, phase B (Snap settles its confident matches). Imported 74 new entries from the batched Savant workers.

- Advisories done: 26,157 of 33,448 (78.2%), 0 per hour this run
- Registry: 24 starting entries + 4,668 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 8,109 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 931 too vague, 23 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1098): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (557): Request parameter reflected into HTML without context-aware encoding
- M019 (474): Attacker data reaches an interpreter
- N00223 (466): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (403): Object reference not checked against the caller (IDOR)
- N00062 (337): Privileged endpoint omits caller permission check
- N00018 (321): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (315): State-changing action authorized only by ambient session credential
- N00154 (274): Raw sensitive value copied into a secondary output
- N00206 (189): External entity resolved from untrusted XML
- M018 (185): Server fetches an attacker-influenced URL (SSRF)
- N00034 (180): Special key in dynamic assignment reaches prototype accessor
- N00010 (165): Code or resource fetched over an unauthenticated channel
- N00205 (164): Open redirect through an unvalidated destination parameter
- N01471 (161): Persisted form fields rendered as live HTML
- N00215 (136): Framing character in attacker value splits an output record
- N00203 (132): Malicious package published under a name consumers install
- N00309 (126): Dangling delegation to an unclaimed third-party namespace
- N00335 (118): Stored author content rendered unescaped in an administrative listing
- N00227 (116): Untrusted URL emitted as link target without scheme restriction

## Newest entries

- N04668 (under N00214) **Unquoted executable path in a persisted launch command**: A launch command is persisted as a single command-line string, and the executable path is written without quotes. The platform's command-line parser treats the first space as the end of the program name and tries progressively shorter prefixes, so an executable placed in an ancestor directory runs in place of the intended one.
- N04667 (under M011) **Unauthenticated datagram responder enables reflection amplification**: A network discovery service accepts minimal unauthenticated datagrams and answers with a much larger payload without validating that the source address belongs to the actual requester. Spoofing a victim's source address makes the service amplify traffic toward that victim, and two instances can be made to answer each other indefinitely.
- N04666 (under M003) **Catchable signal used to enforce a hard timeout**: A sandbox or service enforces a mandatory execution timeout by sending a signal that the confined process can catch or ignore, instead of an uncatchable termination. Code under the timeout installs a handler or ignores the signal, so the process keeps running past its configured bound.
- N04665 **Shared parse registry entry replaced while outer parser holds it**: A recursive parse of an included document shares a mutable registry of named objects with the parse that invoked it. The included document redefines a name, and registering the replacement drops and frees the previous object even though the outer parser still holds and later uses it, yielding a use-after-free.
- N04664 (under N01136) **Internal drain path decompresses a response outside the caller's streaming limits**: When a client using a streaming API receives a redirect response, the code that drains the connection for reuse reads the whole body and decodes its content encoding. The caller's streaming contract and read limits are not applied to that internal drain, so a small highly compressed redirect body is fully decompressed and allocated before the caller reads anything.
- N04663 (under M011) **Tenant workload without a process-count limit exhausts the shared host**: A service launches per-tenant workloads without defining a limit on the number of processes each may create. A tenant that runs code inside its workload starts processes without bound, so the process table, memory and CPU of the shared physical host are consumed and other tenants on the same hardware are degraded or stopped.
- N04662 (under M011) **Unbounded iteration over attacker-specified span**: A computation iterates once per unit between two attacker-supplied bounds and does expensive work per iteration, with only the ordering of the bounds validated and no maximum on the span. One ordinary read request can therefore force tens of thousands of expensive iterations, and repeated requests exhaust all workers.
- N04661 (under M011) **Front removal from a list inside a loop**: A loop builds its result by repeatedly removing the first element of a list; each removal shifts all remaining elements, so N iterations cost quadratic time. An equivalent loop that removes from the end is linear, which isolates the shift as the cause.
- N04660 (under M011) **Repeated remainder scan per parsed element**: A loop that splits an attacker-supplied delimited value recounts the delimiters in the whole remaining input on every iteration, so each element pays for a full scan of what is left. Total work grows quadratically with the element count, and parsing runs synchronously on a shared worker.
- N04659 (under N01777) **One-time setup repeated inside a request handler**: A request handler performs a registration or initialization step that is meant to run once, appending a new handler or middleware to a process-lifetime structure on every request. The structure keeps a permanent strong reference to each appended entry, so retained memory grows with the request count and is never reclaimed by the collector.
- N04658 (under N00454) **Rejected image dimensions retained after limit check fails**: An image parser enlarges the object's reported dimensions before checking them against a pixel-area limit. When the check rejects the frame, the error path does not restore the previous dimensions, so the object reports the rejected size while its pixel storage is still the small earlier frame. Later ordinary operations size their allocations from the reported size, exhausting memory.
- N04657 (under M004) **Out-of-range integer retyped as arbitrary-precision numeric**: A numeric value supplied to a query adapter is accepted even when it lies outside the adapter's native signed integer range, and the adapter infers a wider arbitrary-precision numeric type for the comparison. Comparing an indexed integer column against that wider type cannot use the index, so the database scans the whole table and a small request consumes disproportionate CPU and I/O.
- N04656 **Timestamp unit mismatch in token validation**: A token carries a timestamp that one path encodes or compares in one time unit while another path interprets it in a different unit. A fresh valid token is therefore compared as if it were far in the past and rejected, denying legitimate peers.
- N04655 (under M016) **Child resource associated without unique identifier check**: A controller associates a child run's status or results with a parent task using only the child's name and owner reference. A principal allowed to create child objects supplies a same-named child with a matching owner reference, and the controller accepts its results as the trusted child's.
- N04654 (under N03011) **Stale-lock verdict trusts writable owner record**: A soft lock decides whether its marker's owner is dead by parsing the process identity recorded in the marker, without checking that the marker is owned by that owner or is not writable by another principal. A local user who can write but not remove the marker forges a dead-owner record, and a contender then breaks the live lock.
