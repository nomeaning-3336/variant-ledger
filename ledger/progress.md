# Ledger build progress

Updated 2026-12-11 18:37 UTC, round 71, phase B (Snap settles its confident matches).

- Advisories done: 12,933 of 33,448 (38.7%), 187 per hour this run, about 110 hours to go
- Registry: 24 starting entries + 2,914 new
- Outcomes: 9,429 decided by Savant, 688 settled by Snap, 1,533 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 377 too vague, 37 failed (retried on the next start)
- Last 600 advisories Savant decided: 28% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=6)
- Savant tokens: 1,424.3M in, 36.3M out ($160.56 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (451): Request parameter reflected into HTML without context-aware encoding
- N00001 (400): Unnormalized user-controlled path component reaches a filesystem operation
- M019 (356): Attacker data reaches an interpreter
- M017 (292): Object reference not checked against the caller (IDOR)
- N00223 (204): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00050 (190): State-changing action authorized only by ambient session credential
- N00062 (167): Privileged endpoint omits caller permission check
- M018 (128): Server fetches an attacker-influenced URL (SSRF)
- N00309 (123): Dangling delegation to an unclaimed third-party namespace
- N00018 (108): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00205 (101): Open redirect through an unvalidated destination parameter
- N00227 (94): Untrusted URL emitted as link target without scheme restriction
- N01471 (94): Persisted form fields rendered as live HTML
- N00335 (90): Stored author content rendered unescaped in an administrative listing
- N00154 (88): Raw sensitive value copied into a secondary output
- N00034 (85): Special key in dynamic assignment reaches prototype accessor
- N00206 (85): External entity resolved from untrusted XML
- N00074 (81): Persisted configuration label rendered as live HTML
- N00215 (80): Framing character in attacker value splits an output record
- N00363 (79): Request parameter interpolated into executable script context

## Newest entries

- N02914 (under N00231) **HTML autoescape inside a JavaScript string literal**: A template engine autoescapes an interpolated value for HTML, but the value is placed inside a quoted JavaScript string literal in a script block. HTML escaping leaves the backslash untouched, and in JavaScript a trailing backslash escapes the quote meant to close the literal, so the value swallows the template's own delimiter and a later interpolated value on the same line is parsed as JavaScript code.
- N02913 (under M022) **Engine config passthrough reaches privileged file access**: A service that executes compute engines for requesters binds requester-supplied configuration entries onto the engine session, and the engine runs with the service's identity. Some engine configuration options select local resources that the engine reads, loads or distributes, so a requester gains access to files the service account can read but the requester cannot.
- N02912 (under N01187) **Expiry validation computed but its rejection discarded**: A bearer token is issued with an explicit expiry window, yet the verifier still evaluates the expiry condition without acting on failure (the rejection is commented out or its outcome is dropped), so a token of any age is accepted. Because the identity and privilege claims carried inside the token are trusted as issued, a captured copy keeps granting its original access indefinitely, including after the account is deleted, suspended or demoted.
- N02911 (under N00241) **Absent optional seed treated as supplied key material**: A key-generation API takes an optional seed or entropy argument and promises secure randomness when it is omitted. The conditional that selects the default does not recognize the value representing absence (for example it compares against null while the caller passes undefined), so the omitted value flows onward as if it were a supplied seed and is coerced into constant key material. Every key produced this way is identical and predictable from public source.
- N02910 (under M011) **Eager attention materializes and retains quadratic score tensors**: An attention layer running in eager mode computes the complete pairwise score/probability tensor of shape [batch, heads, sequence, sequence] instead of using a memory-efficient fused kernel, and assigns it to a persistent attribute of the module so it outlives both the layer and the request. Because the configured input limits (bytes, duration, tokens) still permit a long sequence, per-layer memory grows quadratically with sequence length and is multiplied by every layer that retains its tensor, so one legally accepted input exhausts accelerator memory and terminates the serving process.
- N02909 (under M002) **Web query string promoted to command-line environment**: A runtime option exposes the process's command-line argument vector while serving ordinary network requests, and framework bootstrap logic derives the application environment from that vector without checking that the process was started as a command-line program. The request's query string is therefore tokenized as command-line arguments, so option-like tokens supplied by the requester override environment or configuration values that the HTTP layer otherwise treats as ordinary parameters.
- N02908 (under M007) **Composite-URI wrapper serialization bypasses validation**: A security check meant to keep a dangerous inner URI out of a composite value inspects only the parenthesized serialization of the wrapper and the inner URIs it finds there. The resolver that consumes the same value also accepts the flattened serialization (wrapper:inner,inner), so an inner URI carrying a code-loading parameter is never inspected while the check's success is taken as authorization to resolve the value. The resolver then loads and instantiates attacker-supplied configuration before validating it.
- N02907 (under N00223) **Confidential-client authentication skipped on a sibling token grant**: A token endpoint authenticates a grant request only by the bearer artifact it redeems (a refresh token or authorization code) together with the public client identifier, while a sibling grant on the same endpoint verifies the registered confidential client's secret. A leaked long-lived artifact can therefore be replayed to mint access tokens, and rotation issues a fresh artifact with a renewed expiry on each use, so the leak does not age out until the stored chain is revoked.
- N02906 (under N00015) **Unsupported record variant leaves parser cursor unadvanced**: A record parser dispatches on a version or type field taken from the input. For a variant it does not support, the error branch returns without consuming the record or advancing the cursor, so the enclosing loop re-reads the same bytes indefinitely. Parsing a crafted stream hangs the worker.
- N02905 (under N00005) **Pointer stride computed in the wrong element width**: A typed pointer is advanced by a count that was derived for a narrower scalar element type, so each loop iteration moves several times further than intended. The iteration count comes from untrusted geometry (block counts, rows, channels), so the pointer leaves the allocation while the access still looks in bounds to any surrounding length arithmetic.
- N02904 (under N00340) **Source-mode paste executed on rendered-mode switch**: An editor exposes a raw source view and a rendered view over the same content. Content pasted into the source view is treated as inert text, but switching back to the rendered view parses it as live markup without sanitization, so HTML prepared by an attacker executes in the page origin.
- N02903 (under N01785) **Insecure default binding mode evaluates undeclared form fields as expressions**: A framework option that chooses between data-binding implementations defaults to the value that keeps the expression-evaluating binder in use. When a form-processing view declares no explicit data-binding property mappings, submitted parameter names are treated as expressions, so attacker-supplied names are evaluated as EL.
- N02902 (under M011) **Sandbox resource limits cover memory and stack but not execution time**: An embedded scripting runtime that executes untrusted code enforces caps on memory use and stack depth but imposes no bound on execution time or instruction count. A script that loops or performs expensive computation runs until it finishes, so many such scripts occupy every worker and the service stops answering.
- N02901 (under M024) **Script-facing service returns the privileged internal object instead of its rights-checking API wrapper**: A service exposed to untrusted scripting returns an instance of an internal domain object rather than the public API wrapper for that type. The wrapper is what checks the caller's rights before performing dangerous operations, so the returned raw object makes those operations callable by users who lack the corresponding right.
- N02900 (under N00050) **Opaque-origin sentinel treated as missing origin**: A request-origin validator for state-changing endpoints distinguishes an absent Origin header, which it trusts as same-origin or non-browser traffic, from a present one, but it normalizes the opaque-origin serialization 'null' into the absent case. Opaque browsing contexts such as sandboxed iframes and data: documents send exactly that value, so their forged requests are treated as same-origin and skip cross-origin verification. The check should treat 'null' as an explicit, untrusted origin and reject it unless it was deliberately allowlisted.
