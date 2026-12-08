# Ledger build progress

Updated 2026-12-08 16:00 UTC, round 10, phase A (Savant decides every advisory).

- Advisories done: 670 of 26,295 (2.5%), 280 per hour this run, about 92 hours to go
- Registry: 24 starting entries + 253 new
- Outcomes: 340 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 29 too vague, 0 failed (retried on the next start)
- Last 350 advisories Savant decided: 61% needed a new entry; Snap's confident matches agreed with Savant 85% of the time (n=80)
- Savant tokens: 3.7M in, 1.1M out ($0.95 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (51): Attacker data reaches an interpreter
- N00001 (38): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (19): Object reference not checked against the caller (IDOR)
- N00074 (18): Persisted configuration label rendered as live HTML
- N00018 (14): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (12): Server fetches an attacker-influenced URL (SSRF)
- M011 (11): Charged cost doesn't bound actual work
- N00044 (11): Request parameter reflected into HTML without context-aware encoding
- M007 (10): Parser differential
- M024 (9): Privileged interface reachable by untrusted callers
- N00062 (9): Privileged endpoint omits caller permission check
- M004 (8): Unbounded arithmetic reaches a special value
- N00056 (8): Template sandbox does not isolate the host runtime
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00034 (6): Special key in dynamic assignment reaches prototype accessor
- N00050 (6): State-changing action authorized only by ambient session credential
- N00079 (6): Cyclic reference chain resolved without a visited set
- N00203 (6): Malicious package published under a name consumers install
- N00206 (6): External entity resolved from untrusted XML
- M010 (5): Degenerate input passes verification

## Newest entries

- N00253 (under N00205) **Scheme-relative request path reflected into a directory redirect**: A server maps a request path to a filesystem location and, when the path resolves to a directory, redirects by appending a slash to the raw request path. If that path begins with a double slash, the generated Location value is a scheme-relative URL, so the browser resolves it to an attacker-controlled host rather than to the same origin; encoded dot segments preserve the path shape needed to reach the redirect.
- N00252 (under M017) **Privileged flag path executes before authorization context is resolved**: A handler that mutates or deletes an object by caller-supplied identifier handles an optional privileged flag first, performs the action, and returns before the caller's identity or ownership is loaded. The ownership (or admin) check is therefore reached only on the non-flagged path, so a user with generic access to the parent container can act on another user's object by setting the flag.
- N00251 (under N00054) **Auto-connect to URL-supplied endpoint leaks stored credential**: A privileged client interface reads a connection endpoint from a URL query parameter and automatically connects on load, attaching a stored authentication token to the connection handshake. Because the endpoint is neither validated nor confirmed by the user, a crafted link sends the token to an attacker-controlled server, which can then replay it against the real service. The victim's client makes the outbound connection, so the attack works even when the service is reachable only from the local host.
- N00250 (under M015) **Authentication token shared across sibling security contexts**: An application defines several independent security contexts, each with its own user provider or trust level, but the authenticated token is stored in and read from one shared location. A token produced by one context is therefore accepted by every other context, so a user authenticated against one provider is treated as authenticated across the whole application.
- N00249 (under M019) **Deserialization allowlist bypass via permitted-class hooks**: A deserializer for untrusted serialized documents restricts instantiable classes with an allowlist, but the permitted classes' own reconstruction logic materializes nested or referenced objects without re-checking them against the list. The attacker-supplied object graph therefore reaches classes and methods the allowlist was meant to exclude, and gadget chains already loaded in the process turn deserialization into code execution.
- N00248 (under M018) **Default-enabled network built-in in embedded policy engine**: An application evaluates attacker-influenced policy or expression code in an embedded interpreter, and the interpreter exposes a network-request built-in that stays enabled unless the host explicitly disables it. A policy author can therefore make the server fetch arbitrary URLs, reaching internal resources and returning their responses to the attacker. The host treats the policy language as a confinement boundary but never restricts which host capabilities the policy may invoke.
- N00247 (under N00154) **Authorization cache persisted to a locally readable file**: An authentication component computes the authorities for logged-in users and caches them in a file on the local filesystem instead of keeping them in memory. The cache is readable by local accounts that are not the users it describes, so local filesystem access discloses which users hold which authorities. The cache persists beyond the request that computed it.
- N00246 (under M016) **Validated identifier and used name disagree in a privileged scope operation**: A privileged internal component that is bound to one tenant performs work for a request that carries two representations of the target scope, a structured identifier and a display name. The component validates the identifier but resolves the operation from the name, which the caller controls, so the component's cross-tenant credentials act on a tenant the caller does not belong to.
- N00245 (under M019) **Field-name sanitization missing on a sibling query builder**: A query optimizer or expression builder turns an attacker-supplied field name into an interpreted query fragment, for example a JSON-extraction expression, by concatenating the name into the generated query text. The field-name sanitization that a sibling helper for the same kind of value applies is absent on this path, so the name is parsed as query syntax rather than as an identifier and can inject predicates, comments, or subqueries.
- N00244 (under M018) **Pinned address bypassed by a transport that re-resolves the host**: An outbound-fetch guard resolves a hostname, checks every resolved address against a blocklist, and enforces the approved address by handing the request a hardened client object whose lookup is pinned to that address. The call site then issues the request through a different HTTP client that does not recognize the pinning option, silently ignores it, and performs its own DNS resolution at connect time. The hostname is resolved twice, so a rebinding name returns a public address during validation and an internal address when connecting, and the request reaches an internal service with the response returned to the caller.
- N00243 (under M007) **Digest checked on a different serialization than the one signed**: A signed container is verified in two steps that hash different serializations of the same element: the reference digest is compared against the element as received, while the signature over the digest container is verified against its canonicalized form. Canonicalization is not the identity, so constructs it rewrites can make the bytes covered by the digest differ from the bytes covered by the signature. An attacker who controls the document's serialization can then have a digest accepted that the signature does not actually protect.
- N00242 (under M016) **Non-following metadata read applied through a following mutation**: A cleanup or error-recovery handler obtains permission bits from a path with a non-following metadata call, then applies them with a call that follows symbolic links. For a symlink entry the bits describe the link while the change lands on its target, so a link inside a directory that cannot be modified still widens the mode of an unrelated file outside it.
- N00241 (under N00061) **Secure random helper silently falls back to a weak generator**: A secure random-number helper tries a strong entropy source and, when that source fails or its output cannot be trusted, falls back to an ordinary pseudo-random generator instead of raising an error. Callers use the returned bytes for tokens, keys or nonces, so the unpredictability they assume silently degrades to whatever the fallback produces.
- N00240 (under M010) **Falsy or non-finite time claim skips validation**: A verifier enforces time-based token claims (expiry, not-before, issued-at) inside one short-circuiting boolean expression that mixes presence checks, truthiness tests and numeric comparisons. A claim value that is zero (falsy), non-finite or non-numeric makes its branch skip or its comparison evaluate false, so the token is treated as unexpired and currently valid instead of being rejected.
- N00239 (under N00223) **Existence-dependent redirect on sibling routes**: An unauthenticated endpoint that resends a verification message selects its redirect target from the outcome of an account lookup: whether the supplied identifier exists and whether its address is already verified. A configuration option that makes the response uniform exists and is enabled by default, but it is honored only by the primary route, so legacy and page routes that perform the same lookup still disclose account existence through the redirect target.
