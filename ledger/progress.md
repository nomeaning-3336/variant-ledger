# Ledger build progress

Updated 2026-12-10 17:44 UTC, round 56, phase B (Snap settles its confident matches).

- Advisories done: 9,975 of 33,448 (29.8%), 1,055 per hour this run, about 22 hours to go
- Registry: 24 starting entries + 2,019 new
- Outcomes: 6,762 decided by Savant, 485 settled by Snap, 1,533 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 289 too vague, 7 failed (retried on the next start)
- Last 600 advisories Savant decided: 20% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=10)
- Savant tokens: 739.9M in, 24.8M out ($86.40 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (404): Request parameter reflected into HTML without context-aware encoding
- M019 (333): Attacker data reaches an interpreter
- N00001 (282): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (266): Object reference not checked against the caller (IDOR)
- N00050 (167): State-changing action authorized only by ambient session credential
- N00223 (156): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00309 (123): Dangling delegation to an unclaimed third-party namespace
- N00062 (120): Privileged endpoint omits caller permission check
- M018 (109): Server fetches an attacker-influenced URL (SSRF)
- N00227 (83): Untrusted URL emitted as link target without scheme restriction
- N00205 (80): Open redirect through an unvalidated destination parameter
- N00074 (79): Persisted configuration label rendered as live HTML
- N00363 (77): Request parameter interpolated into executable script context
- N00312 (73): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00335 (72): Stored author content rendered unescaped in an administrative listing
- N00018 (69): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00034 (69): Special key in dynamic assignment reaches prototype accessor
- N00215 (68): Framing character in attacker value splits an output record
- N00154 (64): Raw sensitive value copied into a secondary output
- N00260 (64): Stored XSS through unescaped uploaded file or directory name

## Newest entries

- N02019 (under N00085) **Proxy credential attached to tunneled request meant for origin**: A client that tunnels a request through a forward proxy sends the proxy's authentication header inside the tunnel to the origin. The request-building code decides whether to attach proxy credentials and which request target to use from a predicate that does not match the predicate used to decide tunneling, so a scheme that is tunneled still receives hop-scoped credentials.
- N02018 **Shared page cache written through in-place kernel operation**: A kernel operation that transforms data in place can be given pages of a file the attacker can only read, so it writes into the file's cached pages. Because the page cache is shared by every mount of the same underlying layer, the modified contents become visible to other isolated workloads that execute or read that file, including higher-privileged ones.
- N02017 (under M003) **Client-requested security relaxation honored without entitlement check**: A privileged executor accepts security-relaxing options (disabling a sandbox or syscall/mandatory-access profile) from the request payload supplied by a pluggable or untrusted front end. The user-facing entitlement that should gate those options is enforced only by the honest client, so the server applies the relaxation without verifying that the entitlement was granted.
- N02016 (under M011) **Concurrency limit parameter silently ignored by batch iterator**: A batch helper accepts a concurrency or limit argument that callers rely on to bound in-flight work, but its implementation starts every item regardless of that argument. The attacker controls the number of items, so the effective concurrency and resource use scale with the input rather than with the configured bound.
- N02015 (under M010) **Stored credential verifier accepted in place of the secret**: A password check compares the submitted value directly against a stored hash or derived verifier when a configuration option disables hashing or salting. Possession of the stored verifier alone then satisfies the check, so the secret itself is never needed.
- N02014 (under N00048) **Foreign struct layout mismatch with platform ABI**: A binding declares a C struct passed by pointer to an operating-system call, but its field layout or size differs from the real definition on one or more targets. The call writes or reads using the true layout, so fields land past the end of the declared storage and overflow the caller's buffer.
- N02013 (under M016) **Mutating endpoint authorized with a read-level permission**: A state-changing endpoint that overwrites stored state for a shared object checks only a read-level permission on that object instead of the write-level permission its effect requires. A principal who may only view the object can therefore invoke the write path and replace the stored state.
- N02012 (under M014) **Security check result computed but not enforced**: An authorization or security-context check builds a denial result but never raises, returns, or otherwise acts on it, so the protected operation proceeds regardless of the check's outcome. The check looks present in code review and may be exercised by tests that only cover the authorized path.
- N02011 (under M020) **Shared dedupe key across tenants suppresses another principal's event**: A replay or idempotency store records each processed event under a key built only from event fields. When the key omits the tenant, account or route, one principal's event marks a different principal's event with the same fields as already processed, so the legitimate event is dropped without an error.
- N02010 (under N00586) **Unwind through user callback leaves container ownership inconsistent**: A container's mutating operation invokes user-supplied code (default construction, element drop, or a hook) between allocating slots and updating its bookkeeping. If that code panics or unwinds, the container can record a slot as live while it is uninitialized, or keep ownership of a value the user drop already released. Later cleanup or resize then drops garbage or drops the same value twice.
- N02009 (under M011) **Sparse attacker index inflates stored extent that later scans traverse**: A parser stores an attacker-supplied sparse index (row, column or record number) and raises a cached high-water mark to that value with no maximum. Later operations that iterate from zero up to the stored extent do work proportional to the attacker's number rather than to the data actually supplied, so a tiny input makes every default full-range scan enormous.
- N02008 (under N00001) **Destructive cleanup on error path targets caller-chosen path**: A handler reads a file whose path comes from the request. When parsing the file's contents fails, its error branch deletes the same path as cleanup, so the request's destructive effect is not tied to the file being valid or to any allowed location. The deletion occurs on the failure path, which is often less reviewed than the success path.
- N02007 (under M016) **Principal kind not discriminated in name-based grant lookup**: An authorization check resolves a grant by principal name alone, without also checking the kind or namespace of the principal. Two distinct principal kinds (for example a user and a group) can share a name, so the grant made to one is applied to the other.
- N02006 (under M017) **Global identifier type tag not enforced on resolution**: A global identifier carries a type name and a backing key. Several object types are mapped to the same stored record and each exposes a different field set or permission scope. A generic resolver looks up the key and returns an instance of whichever type it finds without comparing that type to the type named in the identifier or checking the caller's access to the returned type's view, so the caller receives a differently scoped representation of the same record.
- N02005 (under M016) **Marker-file root discovery spoofed by attacker-supplied content**: A tool identifies its trusted metadata directory by testing candidate locations for marker files, and accepts the first candidate that passes weak checks (existence or shape of files, not their validated contents). The genuine metadata location is tested last or not validated, so ordinary files placed at the root of an attacker-supplied tree satisfy the weak checks and redirect the tool's later trusted operations (hook execution, configuration includes, path joins) into attacker-controlled data.
