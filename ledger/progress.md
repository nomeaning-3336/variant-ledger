# Ledger build progress

Updated 2026-12-08 17:40 UTC, round 16, phase A (Savant decides every advisory).

- Advisories done: 970 of 33,404 (2.9%), 185 per hour this run, about 175 hours to go
- Registry: 24 starting entries + 373 new
- Outcomes: 634 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 35 too vague, 0 failed (retried on the next start)
- Last 600 advisories Savant decided: 51% needed a new entry; Snap's confident matches agreed with Savant 85% of the time (n=159)
- Savant tokens: 12.7M in, 2.2M out ($2.36 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (56): Attacker data reaches an interpreter
- N00001 (48): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (33): Object reference not checked against the caller (IDOR)
- N00044 (28): Request parameter reflected into HTML without context-aware encoding
- N00074 (22): Persisted configuration label rendered as live HTML
- M018 (17): Server fetches an attacker-influenced URL (SSRF)
- N00018 (16): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (15): State-changing action authorized only by ambient session credential
- N00062 (13): Privileged endpoint omits caller permission check
- M011 (12): Charged cost doesn't bound actual work
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- N00056 (9): Template sandbox does not isolate the host runtime
- M004 (8): Unbounded arithmetic reaches a special value
- N00034 (8): Special key in dynamic assignment reaches prototype accessor
- N00223 (8): Protection applied on one entry point to an operation but missing on a sibling entry point
- M003 (7): Invariant enforced only by the honest client
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00205 (7): Open redirect through an unvalidated destination parameter
- N00206 (7): External entity resolved from untrusted XML

## Newest entries

- N00373 **Implicit mode option leaves a conflicting earlier mode flag set**: A request object keeps a mode flag that one option sets. A later option that logically selects a different operation is documented to imply that operation, but it only installs the new operation's data fields and never clears the earlier flag. Operation selection still reads the stale flag, so the request performs the earlier operation using the earlier data source while the caller believes the newly supplied data and semantics apply.
- N00372 (under N00022) **Spoofable sender identity drives destructive account action**: An administrative workflow carries out a destructive or privacy-sensitive identity action (account deletion, data export) on the sole evidence of an inbound email whose claimed sender address belongs to the account holder. The receiver neither authenticates the message against the claimed domain's published authentication policy nor requires a second proof of identity or an owner-only confirmation, so a forged message and a genuine one are handled identically.
- N00371 **Recovery token replayable after use and after reissue**: A password-recovery token is validated only by existence and a time window: it is not marked single-use when it is redeemed, and issuing a newer token does not invalidate older ones. A copy of the token kept in mail history, archives, forwards or backups therefore stays a working credential and can reset the account password again and again.
- N00370 **Security notification reports an unverified remaining factor**: When a user removes one registered authentication factor, the resulting security notification states that another factor remains enabled even though none is registered. The message is derived from an assumed or default factor state rather than from the account's actual registered factors, so it gives false assurance that the account is still protected.
- N00369 (under N00154) **Privacy setting bypassed by invertible hash in a public output**: A profile field the user marked private is suppressed on the rendered page, but a deterministic fast hash (such as MD5) of the same field is still published inside a public resource URL, for example an avatar image. The field's value space is small and enumerable (email addresses), so anyone reading the URL can hash candidate values and recover the hidden value; the privacy control covers the display, not the data.
- N00368 **Attacker-shaped uninitialized entries reach destructor dispatch**: A deserializer rebuilds a container from attacker data and takes its element count from that data, while some entries are never written. Those entries occupy reused memory whose contents the same input controls, so a later traversal or destruction pass treats them as valid typed values and calls the function pointers stored in them.
- N00367 **Directory index generation exposes unlinked files**: A web server generates a browsable index for a directory that has no default document, so every file under it can be listed and fetched even though nothing in the application links to it. Files intended to be reachable only by exact path, or not at all, become discoverable by anyone who can request the directory.
- N00366 **Reflected parameter text rendered as trusted page content**: A request parameter is interpolated into the page body as text that appears to be authored by the application. Because the attacker chooses the parameter value, a crafted link displays an arbitrary message (a notice, error, or login prompt) under the legitimate site's identity and origin.
- N00365 (under M004) **Wrapped length sum skips buffer reallocation**: A buffer-growing concatenation computes the required size by adding the current length and the appended length in a fixed-width signed integer. Repeated doubling drives that sum past the type's maximum, where it wraps to a negative value, and the capacity check treats the negative total as already fitting and skips reallocation. The copy that follows still uses the pre-overflow lengths as destination offset and byte count, so it writes far past the unchanged allocation.
- N00364 (under M010) **Zero-length terminator matches any line in a length-prefixed comparison**: A parser looks for the end of a heredoc or delimited string by comparing each input line against the stored terminator with a length taken from the terminator itself. When the terminator is empty the comparison length is zero, so the length-prefixed comparison reports a match for any line. The parser emits an end token that is invalid in the current state, and error recovery re-enters the same search without consuming input, so parsing loops forever.
- N00363 (under N00044) **Request parameter interpolated into executable script context**: A request-derived value is interpolated into inline JavaScript source, such as an argument to a function call, without encoding for the JavaScript context. The browser executes the resulting script, so a value containing JavaScript syntax runs as attacker-supplied code in the page origin.
- N00362 (under N00156) **Account recovery discloses stored contact address for supplied identifier**: A credential-recovery or account-reactivation flow accepts a caller-supplied account identifier and answers with account-specific data, such as the account's stored email address, instead of a uniform acknowledgment. The response therefore both confirms that the identifier exists and discloses the attribute, and the same lookup output can be collected for every candidate identifier. Missing per-source throttling turns the disclosure into a scalable harvesting oracle.
- N00361 (under M016) **Payment reference not bound to the purchased item**: A purchase request carries two independent client-controlled values: a payment reference that determines what is charged, and an item or quantity selection that determines what is delivered. The server validates and charges the payment reference on its own but never binds it to the selected item, so a reference created for a cheap item is accepted on a request for an expensive one and the expensive item is delivered at the cheap price.
- N00360 (under M024) **Cross-site tracing through an enabled request-echo method**: The server implements the HTTP TRACE diagnostic method, which returns the complete received request, including credential-bearing headers, to the requester. Browser content can cause requests to carry the victim's cookies and authorization headers automatically, so script that can issue TRACE cross-origin and read the response obtains those values despite HttpOnly and other script-protection flags.
- N00359 (under M024) **Generic RPC data action executes client-selected object type**: An internal RPC endpoint accepts an action descriptor and parameters from the client and executes the named server-side controller action under the caller's session. A generic list-data action takes the object type from the request and returns its records and fields, so the authorization decision covers the endpoint rather than the requested object and its fields, and the caller reads data the interface never exposes.
