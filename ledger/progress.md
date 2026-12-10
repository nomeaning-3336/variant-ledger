# Ledger build progress

Updated 2026-12-10 12:13 UTC, round 51, phase B (Snap settles its confident matches).

- Advisories done: 8,159 of 33,448 (24.4%), 1,028 per hour this run, about 25 hours to go
- Registry: 24 starting entries + 1,814 new
- Outcomes: 6,246 decided by Savant, 425 settled by Snap, 497 decided by GPT-6.1-Terra, 465 decided by Claude Haiku 5.5, 301 decided by Claude Haiku, 225 too vague, 8 failed (retried on the next start)
- Last 600 advisories Savant decided: 16% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=5)
- Savant tokens: 641.4M in, 23.0M out ($75.61 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (343): Request parameter reflected into HTML without context-aware encoding
- M019 (243): Attacker data reaches an interpreter
- M017 (224): Object reference not checked against the caller (IDOR)
- N00001 (199): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (141): State-changing action authorized only by ambient session credential
- N00223 (121): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00309 (111): Dangling delegation to an unclaimed third-party namespace
- N00062 (95): Privileged endpoint omits caller permission check
- M018 (80): Server fetches an attacker-influenced URL (SSRF)
- N00227 (71): Untrusted URL emitted as link target without scheme restriction
- N00363 (70): Request parameter interpolated into executable script context
- N00205 (68): Open redirect through an unvalidated destination parameter
- N00312 (67): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00335 (64): Stored author content rendered unescaped in an administrative listing
- N00074 (61): Persisted configuration label rendered as live HTML
- N00215 (61): Framing character in attacker value splits an output record
- N00260 (60): Stored XSS through unescaped uploaded file or directory name
- N00293 (58): Unbounded online credential guessing
- N00018 (55): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00034 (55): Special key in dynamic assignment reaches prototype accessor

## Newest entries

- N01814 (under M019) **Quoting function from a different shell dialect**: A value is escaped with a quoting routine written for one shell's grammar and then embedded in a script run by a different shell. Where the two grammars disagree about an escape character inside quotes, the string literal ends at a different place than the quoting routine assumed, and the text that follows is executed as a command substitution.
- N01813 (under N00232) **Allowlist origin derived from client Host header**: A validator builds the trusted origin or URL prefix it checks against from the request's Host header, which the client controls. A URL that begins with the attacker-chosen host satisfies the prefix check, and the server then fetches that URL from its own network position.
- N01812 (under N00195) **Access constraints silently unenforced when authentication configuration is absent**: Access-control rules declared for resources are enforced only when an accompanying authentication or login configuration element is present. When that element is omitted, the declared constraints are not applied and requests to the protected resources succeed without credentials, so the failure is open rather than closed.
- N01811 (under M015) **Issuer-signed credential replayed without proof of key possession**: A credential signed by a trusted issuer embeds a public key or identity that the presenter is meant to hold the private key for, but the verifier only checks the issuer signature and expiry. Because no step proves the presenter holds the matching private key, anyone who captured the credential can present it unchanged and be accepted as its subject.
- N01810 (under M019) **Version field selects package source via specifier syntax**: A field documented as a version is concatenated into a package specifier that the installer resolves. Specifier syntax beyond version ranges (local-path, alias, or URL forms) makes the installer fetch a different package source, and the application then loads code from the installed location, so the version field selects the code that runs.
- N01809 (under M023) **Late response reinstalls state after invalidation**: A request issued before a session-invalidating action (logout, disabling a component) returns a response whose state-setting headers reflect the state at request time. The client applies those headers when the delayed response arrives, so the invalidated state is reinstated because in-flight requests are not cancelled or fenced against the invalidation.
- N01808 **Growable buffer write position not covered by capacity**: A growable in-memory buffer lets a cursor or offset be moved past its current end without allocating. The next write grows the buffer by the write length plus slack rather than to the resulting end position, then copies at the cursor, so the copy lands past the allocation.
- N01807 (under N00018) **Attacker pattern compiled into automaton without build-cost bound**: A pattern supplied by the caller is compiled synchronously into an automaton or state machine before any matching. Bounded but nested repetition can make that construction explode in states and time, and the compile step has no timeout, size cap, or buildability check. The stall happens even though matching the same pattern would never run.
- N01806 **Side effect ordered before authorization in batch path**: A bulk variant of an operation runs a user-defined pre-transaction hook before the authorization decision for the whole action. A caller who is not permitted to perform the operation still causes the hook's side effects to execute, even though the request is ultimately rejected.
- N01805 (under N00075) **Challenge nonce echo not verified in final exchange message**: A multi-message challenge-response exchange has the verifier issue a fresh nonce in an earlier message, but the final client message is accepted without checking that it echoes that nonce. The final proof is therefore not bound to the current challenge, so an exchange recorded or relayed from another session can be accepted.
- N01804 (under M010) **Token verification nested under optional policy filter**: A verifier runs its cryptographic credential check only inside branches guarded by optional policy lists (for example required roles or required permissions). When those lists are empty in the default or documented basic configuration, the branch is skipped and only a presence check on the credential remains, so any non-empty value is accepted and the protected handler runs without the credential ever being validated.
- N01803 (under N00056) **Writable shared prototype reachable through a leaked host object**: A sandbox exposes host-realm objects to untrusted code. Walking the prototype chain of such an object reaches a base class shared across the host, and that shared prototype is writable. Untrusted code replaces a method on the shared prototype, and when host internals later invoke that method on a host object, the replacement runs with host authority.
- N01802 **Codegen stack height not updated after operand compilation**: A code generator tracks the current operand-stack depth as it compiles nested expressions, but does not increment the tracked height after compiling one operand. Later stack-relative references (DUP, SWAP, variable slots) are then computed against the wrong depth and address a different stack slot than the one the source meant.
- N01801 (under M024) **Remembered consent reused for an unverifiable client**: An authorization server skips the user consent step when a client was approved earlier, but the client's identity cannot be verified (for example a public client with no secret). Anyone who can present the same client identifier inherits the earlier approval, so consent is granted without a user decision.
- N01800 (under M011) **Producer ignores consumer backpressure on streamed response**: An endpoint streams a response body from a producer into an output buffer without honoring the consumer's flow-control signal. When a slow or non-reading client stops draining, the producer keeps enqueuing chunks, so server memory grows with what the producer can generate rather than with what the client has accepted.
