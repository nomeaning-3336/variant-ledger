# Ledger build progress

Updated 2026-12-14 07:51 UTC, round 142, phase B (Snap settles its confident matches). Imported 35 new entries from the batched Savant workers.

- Advisories done: 33,341 of 33,448 (99.7%), 0 per hour this run
- Registry: 24 starting entries + 5,111 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 14,987 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,237 too vague, 0 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1124): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (835): Request parameter reflected into HTML without context-aware encoding
- M019 (737): Attacker data reaches an interpreter
- N00223 (656): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (484): Object reference not checked against the caller (IDOR)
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

- N05111 (under M016) **Internal operation type dispatched through login**: A request-handling layer does not validate the operation type of non-HTTP API requests. An operation meant for internal use is then handled by the login path, which mints a token; identity resolution can attach policies to that token even though no login was intended.
- N05110 (under N00223) **Security filter keyed to an optional request field**: An access-control proxy injects visibility filters into backend requests only for a request shape that carries a particular optional field. A request omitting that field is forwarded without the filters, so the backend returns records the caller is not authorized to see.
- N05109 **Cache outlives the objects it holds**: A per-request cache keeps objects whose lifetime is owned by another subsystem (a realm or collector) and is not cleared when the request ends. A later request reuses an entry that its owner has already removed or freed, so using the cached object touches detached memory, a use-after-free.
- N05108 **Embedded NUL in an argument forges extra process arguments**: A process-spawning wrapper serializes caller-supplied arguments into the NUL-separated command line expected by the native spawn interface, but does not reject NUL characters inside an argument. The native side cannot distinguish an embedded NUL from the separator, so the text after it becomes an additional argument; a caller who controls part of an argument therefore injects arguments the wrapper never intended.
- N05107 **Inline-assembly operand declared read-only while the assembly mutates it**: A safe wrapper contains an inline-assembly block whose operands are all declared with a read-only constraint even though the assembly writes to the pointers and values it receives. The compiler is entitled to assume those operands are unchanged across the block, so the mutation is undefined behavior and can be miscompiled; the wrapper exposes no unsafe requirement to its callers.
- N05106 **Swallowed provisioning error leaves trust store empty and falls back to default trust**: A security component loads its trust anchors from configured certificate files and installs them only when loading succeeded and the resulting set is non-empty. Errors from loading or provisioning are swallowed and reported as success, so the trust set stays empty, the installation step is skipped, and the consuming TLS layer treats the unset client CA pool as 'use the platform default roots'. Client-certificate authentication then succeeds for certificates from any issuer in that broader default set instead of only the configured private CA.
- N05105 (under M019) **Media-library option carries output path**: A request-supplied processing option (such as an output format) is passed to a media-processing library without validation. The library's option syntax also determines the output location, so a crafted value makes it write attacker-controlled bytes to a path outside the intended working directory.
- N05104 **Configuration scope inferred from the highest-precedence source present**: A helper that must return the installation's own configuration file takes the highest-scope configuration source that exists. When higher-scope sources are absent, empty or deliberately disabled, a repository's local configuration is returned as the installation configuration. Downstream components treat that path as trusted installation state, so settings and credentials intended for one repository are applied to another.
- N05103 **Rejection of an unauthorized network source shuts down the listener**: A server configured to deny connections from source addresses outside an authorized set reacts to such a request by shutting down its API listener instead of rejecting that one connection. One unauthenticated request from an unlisted address therefore stops all HTTP service.
- N05102 (under M014) **Multi-valued identity field coerced to string defeats security matcher**: A security rule extracts an identity field that may hold a list of values, coerces it to one joined string, and tests that string with a prefix match. When the relevant value is not the first element, the rule concludes the object does not belong to the protected class and skips the checks it would otherwise apply.
- N05101 **Native declaration narrower than implementation write**: A native function's public declaration specifies a narrower output type or buffer size than the implementation actually writes. A caller allocates storage from the declaration, and the implementation stores a wider fixed-width value past the end of that storage.
- N05100 (under N03632) **Capacity-limit panic on attacker-grown collection**: A host runtime exposes a collection to untrusted code and lets the caller add elements without a practical cap. The backing collection panics when it reaches its internal capacity limit instead of returning a recoverable error, and the panic is not contained at the trust boundary.
- N05099 **One transition-stub family left unupdated by an unwind refactor**: A host-to-guest transition mechanism is reworked so that each stub records per-call runtime state (such as the trap landing target) that shared error handling later reads. One family of transition stubs, reachable only through unusual intrinsic type signatures, is not converted and records nothing, so on error the shared path reads zeroed state and transfers control to address zero. A crafted module therefore crashes the host deterministically (segfault or assertion failure).
- N05098 (under M005) **Model chat-template special tokens in untrusted content forge role boundaries**: Untrusted content an agent ingests (tool output, fetched pages, documents) is wrapped into model messages without neutralizing the tokenizer's special-token literals. The tokenizer maps those literals to structural role delimiters, so attacker text becomes an authoritative system or operator turn that the model follows, and any tools available to the agent then execute the attacker's instructions.
- N05097 **Security decorator silently omitted on the default entry point**: A compiler accepts a source-level mutual-exclusion decorator on the special default/fallback function but never emits the corresponding lock in generated code, while ordinary functions receive it. The annotation is accepted without error, so the deployed contract lacks the protection its source declares.
