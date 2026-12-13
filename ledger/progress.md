# Ledger build progress

Updated 2026-12-13 11:49 UTC, round 111, phase B (Snap settles its confident matches). Imported 628 new entries from the batched Savant workers

- Advisories done: 25,058 of 33,448 (74.9%), 378,367 per hour this run, about 0 hours to go
- Registry: 24 starting entries + 4,594 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 7,044 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 897 too vague, 25 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1096): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (555): Request parameter reflected into HTML without context-aware encoding
- M019 (470): Attacker data reaches an interpreter
- N00223 (456): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (383): Object reference not checked against the caller (IDOR)
- N00062 (335): Privileged endpoint omits caller permission check
- N00018 (316): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (315): State-changing action authorized only by ambient session credential
- N00154 (234): Raw sensitive value copied into a secondary output
- M018 (182): Server fetches an attacker-influenced URL (SSRF)
- N00034 (179): Special key in dynamic assignment reaches prototype accessor
- N01471 (159): Persisted form fields rendered as live HTML
- N00010 (156): Code or resource fetched over an unauthenticated channel
- N00206 (133): External entity resolved from untrusted XML
- N00215 (133): Framing character in attacker value splits an output record
- N00309 (126): Dangling delegation to an unclaimed third-party namespace
- N00205 (121): Open redirect through an unvalidated destination parameter
- N00335 (118): Stored author content rendered unescaped in an administrative listing
- N00227 (116): Untrusted URL emitted as link target without scheme restriction
- N00005 (103): Native parser reads out of bounds on untrusted source

## Newest entries

- N04594 (under M011) **Unreaped child processes exhaust the process table**: A component spawns external helper processes for events but never waits for or reaps them, so each run leaves a zombie process-table entry. Repeating the events, whether through normal activity or attacker-driven event frequency, accumulates entries until the process table is full and no new process can be created.
- N04593 **Failed authentication leaves a command-capable session**: An authentication failure path returns without fully discarding the protocol session and its command state. The partially initialized connection still accepts and executes ordinary commands, so a client that speaks the backend protocol directly can drive it past the failed login into command execution under the service's database privileges.
- N04592 (under N00414) **Buffered-byte count mistaken for consumed request body in a forwarding proxy**: A forwarding proxy treats a request stream's current buffered byte count of zero as proof that a body parser already consumed the body. The same count is zero before any body byte arrives, and a parser that declined the declared media type can leave a truthy parsed body without reading the stream. The proxy serializes that empty body, rewrites the upstream content length, and then the still-live request stream is piped to the same persistent upstream connection, so the backend consumes the synthesized body at the declared length and parses the withheld bytes as a second request.
- N04591 (under M002) **Internal control metadata accepted from an untrusted URL fragment**: A component passes internal control data between subcomponents by embedding reserved keys in a URL fragment, and the receiving parser accepts that fragment from any URL. An attacker-authored URL can therefore supply the reserved keys, which are applied as request options such as extra headers or a proxy selection to a later request, so the victim's request is redirected through or enriched with attacker-chosen transport settings.
- N04590 (under N03510) **Borrowed index re-evaluated between check and mutable access**: A safe API obtains an index or key by calling a caller-implemented borrow operation and uses the returned value to fetch a mutable reference, without retaining the value it validated. An implementation that returns different values on successive calls makes the fetch target a different element, so two mutable references can alias the same storage.
- N04589 **In-place merge retains references into transient source**: An in-place optimization combines a long-lived target with an expression that borrows from transient input instead of cloning it. The target keeps references into the transient input's backing buffer, which is freed when that input's lifetime ends, and later reads of the target expose freed memory.
- N04588 **Growth request at existing capacity frees live storage**: A growable container that has spilled its storage to the heap treats a grow request whose size equals its current capacity as a reallocation and releases the existing buffer, while the container keeps referencing it. Later access or destruction uses the freed buffer, producing a double free or use-after-free.
- N04587 (under M011) **Unbounded backing-store scan per request**: A query handler reads an entire stored corpus and rebuilds an in-memory index for every request, so work and memory scale with the size of the backing data rather than with the request or its result set. The path is reachable without authentication and applies no scan, result or rate bound.
- N04586 (under M011) **Shared-namespace resource outlives its creator's accounting**: A workload allocates kernel resources (such as shared-memory segments) inside an IPC namespace that it shares with another party. The resources are owned by the namespace rather than by the workload, so killing the workload and removing its cgroup does not release them while the other party keeps the namespace alive. The workload is restarted and repeats the allocation, so memory consumption grows without bound until the host is exhausted.
- N04585 (under M011) **Per-occurrence normalization over an undeduplicated match list**: A routine collects every occurrence of a pattern in the input into a list without deduplicating, then performs a whole-input pass for each entry. Work grows with the product of occurrence count and input length, so crafted input of ordinary length costs quadratic time.
- N04584 (under M011) **Tree copy dereferences links and expands their targets**: A cross-filesystem move falls back to copying a directory tree and resolves symbolic links as ordinary entries, copying the contents of their targets. A small source tree therefore expands into an arbitrarily large destination and duplicates data from outside the source, while link cycles amplify recursion.
- N04583 (under M011) **Unbounded return data from an untrusted callee consumed by a helper**: A helper calls a caller-supplied contract and processes its entire return payload, so the callee decides how much gas and memory the caller spends. The operation is assumed to have a bounded cost, but neither the amount of returned data nor the work done on it is capped.
- N04582 (under M011) **Attacker-chosen array index in a structured field name forces full-length iteration**: A parser interprets bracket notation in a submitted field name and uses a numeric index from it as an array position, so one huge index produces an array of maximal length. A later field with a non-numeric key for the same base converts that array to an object by visiting every position, so CPU cost is set by the index rather than by the size of the request.
- N04581 (under N00029) **Non-reentrant identity lookup shares one result buffer across concurrent connections**: A service resolves a peer's user or group identity with a non-reentrant library call that returns a pointer to process-global storage. Concurrent connections overwrite that storage between resolution and authorization, so one peer is attributed another peer's identity and the process may crash under contention.
- N04580 (under M008) **Concurrent output rewrites an interactive consent prompt**: A sensitive permission prompt is drawn on a shared terminal while untrusted code can still write to that terminal. Concurrent output clears or overwrites the prompt text, so the user answers a generic-looking question that is then applied to the original permission request.
