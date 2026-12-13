# Ledger build progress

Updated 2026-12-13 21:25 UTC, round 140, phase B (Snap settles its confident matches). Imported 12 new entries from the batched Savant workers.

- Advisories done: 33,123 of 33,448 (99.0%), 0 per hour this run
- Registry: 24 starting entries + 5,076 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 14,788 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,218 too vague, 1 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1122): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (834): Request parameter reflected into HTML without context-aware encoding
- M019 (731): Attacker data reaches an interpreter
- N00223 (651): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (483): Object reference not checked against the caller (IDOR)
- N00062 (478): Privileged endpoint omits caller permission check
- N01471 (431): Persisted form fields rendered as live HTML
- N00050 (343): State-changing action authorized only by ambient session credential
- N00154 (332): Raw sensitive value copied into a secondary output
- N00018 (329): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (316): Server fetches an attacker-influenced URL (SSRF)
- N00206 (270): External entity resolved from untrusted XML
- N00335 (211): Stored author content rendered unescaped in an administrative listing
- N00203 (205): Malicious package published under a name consumers install
- N00205 (201): Open redirect through an unvalidated destination parameter
- N00034 (186): Special key in dynamic assignment reaches prototype accessor
- N00010 (174): Code or resource fetched over an unauthenticated channel
- N00215 (172): Framing character in attacker value splits an output record
- N00227 (163): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N05076 (under N04226) **Permissive trust policy skips signature freshness, enabling rollback**: A verifier running under a permissive trust policy accepts signed artifacts without enforcing signature expiry or revocation. A party that controls artifact storage can therefore serve an older artifact whose signature is no longer valid, and the consumer treats it as current.
- N05075 (under M005) **Caller account type used as cross-chain origin proof**: A cross-chain utility treats a direct call from an externally owned account as a cross-chain call, even though the call was not started on the other chain. The origin decision is therefore not bound to authenticated bridge-delivered message metadata, so a direct caller reaches behavior intended only for bridged messages.
- N05074 (under N04013) **Prefix-matched cleanup deletes records outside the caller's scope**: A destructive side effect of deleting one object selects stored records by a prefix of the caller-influenced logical path instead of by exact identity and owner scope. The prefix query therefore matches records whose paths extend the deleted path but belong to other principals, and those records are deleted under the caller's authority.
- N05073 (under N01896) **Self-update authenticated by a digest from the payload's own origin**: An executable self-update downloads both the replacement binary and its integrity digest from the same origin and verifies only that the binary matches that digest, with no signature or independent trust anchor. An attacker who controls that origin, or the cleartext path to it, supplies a malicious binary together with a matching digest, and the update mechanism replaces the running executable with it.
- N05072 **Queued pipelined request dispatched after fatal parse error**: A connection reader with request lookahead enabled queues the next pipelined request while the current one is still being parsed. When parsing the current request fails, the error path decides to close the connection, but the already-queued request is not discarded and a worker proceeds to service it, so a request that connection state says must never run is executed.
- N05071 (under M016) **Consensus time unbound to verified commit data**: A consensus node verifies commit signatures over one representation of validator commit data but derives block time from another field or set of values that the verified representation does not cover. A faulty participant can therefore push the derived time outside the guarantee that authenticated commit data is supposed to establish.
- N05070 **Derived-asset genesis accepted without parent consumption**: A validator treats a genesis record for a derived asset as valid after checking only the derived asset's own fields, without verifying the protocol-required burn or consumption of the parent asset. A submitter can therefore create a derived asset that appears valid while the parent asset's supply is untouched.
- N05069 **Cache-partition mismatch without fallback search**: A producer stores a derived result record in one of several cache partitions selected by correlation data, while the processing unit that needs the record searches only the partition it expects and does not fall back to the others. The record is therefore treated as missing and dependent processing stalls even though it was persisted.
- N05068 (under M011) **Pool capacity ratcheted by attacker-sized input**: A shared pool resizes its internal storage to fit the largest attacker-influenced value it has processed and keeps that enlarged size for later allocations. Later ordinary work reuses the oversized buffers, so retained memory stays at the attacker-chosen high-water mark even after the large input is gone, and sustained input drives the process toward exhaustion.
- N05067 (under M011) **Nested rescan over predicate and span grid**: A corpus instance builder iterates every attacker-supplied predicate and, for each one, scans every span column and span looking for a matching head span. Placing the only matching head in the last column defeats the early exit, so work grows as the product of predicate count squared and spans per column with no work cap.
- N05066 (under M011) **Unauthenticated reconnect requests amplify into downstream pending state**: A relay forwards every caller-supplied reconnect request to a downstream host without deduplicating or capping its pending-request map. The per-source limiter is keyed on a source address the caller can spoof, and its cleanup can clear all limiter state, so unauthenticated requests from many claimed sources multiply downstream work and memory.
- N05065 (under M011) **Guest-controlled host resource exhaustion in sandbox host APIs**: A host runtime exposes sandboxed guests to host APIs that accept guest-chosen resource counts, buffer sizes and data volumes without per-call or aggregate limits. A guest repeatedly requests handles, large host allocations, or buffered I/O, so host memory and CPU consumption are set by the guest rather than by any accounted cost.
- N05064 (under N02179) **Host extension functions enabled for untrusted stylesheets**: A stylesheet or transform engine processes a stylesheet supplied by an untrusted party with its host-extension mechanism still active, so namespace-qualified constructs in the stylesheet can call host-language classes and methods instead of performing pure transformation. Because the engine runs in-process, reaching a runtime or process-execution API from the stylesheet yields code execution with the rendering process's authority.
- N05063 (under N02760) **Expansion limits enforced on one entity source only**: A parser enforces entity-expansion limits (total expansions, expanded length, entity count and entity size) only for entities declared in a document type declaration, while numeric character references and predefined entities are replaced by a separate loop that performs no accounting. A document built entirely from numeric references therefore bypasses every configured limit and materializes output proportional to the number of references.
- N05062 **Composite argument size assumed uniform in code generation**: A code generator lays out function arguments on the stack assuming every element of a composite type occupies one machine word. For nested arrays or structs whose members are wider than a word, the emitted copy uses offsets and lengths that do not match the real layout, so the callee reads and writes past the intended slots and returns incorrect values or corrupts the stack.
