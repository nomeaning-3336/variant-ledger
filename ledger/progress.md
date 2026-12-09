# Ledger build progress

Updated 2026-12-09 01:09 UTC, round 23, phase A (Savant decides every advisory).

- Advisories done: 2,049 of 33,404 (6.1%), 227 per hour this run, about 138 hours to go
- Registry: 24 starting entries + 703 new
- Outcomes: 1,686 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 62 too vague, 20 failed (retried on the next start)
- Last 600 advisories Savant decided: 32% needed a new entry; Snap's confident matches agreed with Savant 89% of the time (n=136)
- Savant tokens: 67.8M in, 6.2M out ($9.86 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (77): Attacker data reaches an interpreter
- M017 (74): Object reference not checked against the caller (IDOR)
- N00044 (71): Request parameter reflected into HTML without context-aware encoding
- N00001 (69): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (46): State-changing action authorized only by ambient session credential
- N00074 (36): Persisted configuration label rendered as live HTML
- N00062 (32): Privileged endpoint omits caller permission check
- N00223 (30): Protection applied on one entry point to an operation but missing on a sibling entry point
- M018 (27): Server fetches an attacker-influenced URL (SSRF)
- N00309 (22): Dangling delegation to an unclaimed third-party namespace
- N00018 (21): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00293 (21): Unbounded online credential guessing
- N00363 (19): Request parameter interpolated into executable script context
- N00205 (18): Open redirect through an unvalidated destination parameter
- N00312 (17): Sensitive service reachable from untrusted networks with anonymous access enabled
- M003 (16): Invariant enforced only by the honest client
- N00335 (16): Stored author content rendered unescaped in an administrative listing
- N00260 (15): Stored XSS through unescaped uploaded file or directory name
- N00227 (14): Untrusted URL emitted as link target without scheme restriction
- N00005 (13): Native parser reads out of bounds on untrusted source

## Newest entries

- N00703 (under M002) **Unverified address ownership in traffic-proxy service declaration**: A node-local traffic proxy programs forwarding rules from service objects that declare a listening address. Address fields meant to be assigned by the infrastructure (a status ingress address) or that name arbitrary external endpoints are accepted from any caller with ordinary service-write rights without verifying that the claimant owns the address, so traffic destined for the claimed address is delivered to the claimant's backend and can be intercepted.
- N00702 (under N00154) **Private content captured in a published screen recording**: A recorded meeting or demo captures a presenter's screen while it displays internal-only material, such as a private issue report together with its URL, code snippets and vulnerability description. The recording is published to a public media channel without a content review or redaction step, so viewers who hold no access to the source system can see the restricted material.
- N00701 (under N00371) **One-time activation token reusable across sessions and identities**: A one-time credential delivered by email for account activation is accepted repeatedly: redeeming it neither consumes nor invalidates it, and it is not bound to the account or identifier it was issued for. The same link can therefore be opened in several independent sessions, each submitting a different username, and each request creates or activates an account.
- N00700 (under M002) **Reserved value defers decoding to an unvalidated companion**: A validated field carries a reserved value that a downstream consumer interprets as a directive to take the effective value from a companion structure instead of the field, and it decodes that structure without re-validating it. The validator does not share that interpretation and treats the reserved value as ordinary, so a record whose companion was never verified is presented to the consumer as a validated record carrying attacker-chosen content.
- N00699 (under N00285) **Generic constructor on a class with a restricted value representation**: A class whose instances are normally produced only by dedicated runtime APIs (interned identifiers or other immediate values) still inherits the generic constructor. Calling it produces an instance whose internal payload is unset or invalid instead of naming a valid table entry, and a standard native method of that class interprets the payload as a valid index or object reference and dereferences it without validation. The type invariant is preserved only by not exposing construction, so untrusted script turns an ordinary method call into a native crash.
- N00698 (under M007) **Request path taken from client-supplied URL-override headers**: A request abstraction derives the request path from client-supplied override headers (headers carrying an original or rewritten URL) instead of from the request line, and downstream dispatch resolves handlers or files from that path without validating it. The attacker therefore chooses the path the dispatcher acts on, reaching local files or handlers outside the intended route set.
- N00697 (under M004) **Geometric allocation round-up overflows to zero**: A helper chooses an allocation size by repeatedly doubling a base value until a derived usable size reaches a requested target. In a fixed-width integer the doubling wraps to zero for sufficiently large targets, so the helper returns a value far smaller than requested; callers then subtract a header length from it or pass it to allocation, producing an undersized or huge allocation whose later writes are not bounded by the requested size.
- N00696 (under M002) **Organization privilege inferred from unverified email domain**: An account's role or benefit is derived from the domain part of the email address supplied at signup, so an address that merely claims to belong to an organization receives that organization's privileges. The claim is not checked against mailbox ownership or actual membership, and the resulting team status is applied to profile capabilities and to server-side actions such as order pricing.
- N00695 (under N00116) **Empty string's null buffer written by a mutation helper**: A string with no contents is represented internally with a null heap data pointer and zero length. A mutating operation invokes a helper that makes the string writable without checking whether that pointer is null, and the helper writes a terminator at the string's length offset through the pointer, so the write targets address zero. A short script that creates an empty string, indexes it, runs the garbage collector and then performs an in-place case conversion reaches the null write and crashes the interpreter.
- N00694 (under M004) **Partial-block length check overflows on oversized update**: An incremental digest retains a partial block from an earlier update. A later update supplies an input length near the maximum of the length type, and the length check that accounts for the retained partial-block state overflows instead of rejecting the input. The update then proceeds with the oversized length and writes past the heap buffer holding the digest state, corrupting adjacent memory.
- N00693 (under M015) **Credential reused across delegated transfers to other origins**: A credential supplied for a primary resource is kept in shared client state and attached to every follow-on transfer performed for the same operation, including transfers to different hosts or over protocols without transport security. The credential is never bound to the origin or scheme it was intended for, so locations named by an attacker-influenced resource descriptor receive it.
- N00692 (under N00567) **Unauthenticated metrics endpoint exposes runtime internals**: An operational metrics or monitoring endpoint is served on an interface reachable by untrusted clients and, with no authentication, reports internal runtime behavior such as garbage-collection cycle durations. The figures are meant for operators, and exposing them lets an outsider fingerprint the runtime and infer its resource and pause behavior.
- N00691 (under M011) **Unbounded-length stored display field rendered across many surfaces**: A user-controlled display field is persisted without any maximum-length validation, so arbitrarily large values are stored. Every surface that renders the value performs work proportional to its length, and the value is processed again each time it appears (page loads, contact lists, message lists, mobile clients), so a single oversized value degrades or crashes all of them. Repeated writes to the field amplify the server-side cost.
- N00690 (under M019) **Trusted-origin download of reflected executable content**: A response from a trusted origin reflects an attacker-controlled stored value into a machine-readable body, and a download link uses a client-side filename override to save that body with an executable extension. When the victim opens the downloaded file, the embedded value is interpreted as commands by the local shell or another file-type interpreter, so the trusted origin lends credibility to attacker code.
- N00689 (under N00169) **Privileged maintenance follows attacker-swapped directory symlink**: A privileged maintenance process creates files and changes their ownership inside a directory that an unprivileged service account can rename or replace. By racing the operation and substituting a symbolic link for that directory, the account redirects the privileged write and ownership change into an attacker-chosen location outside the intended tree. If that location is later consumed by a privileged context, the planted content executes with the privileged process's rights.
