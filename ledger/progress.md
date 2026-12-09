# Ledger build progress

Updated 2026-12-09 00:23 UTC, round 22, phase A (Savant decides every advisory).

- Advisories done: 1,854 of 33,404 (5.6%), 217 per hour this run, about 145 hours to go
- Registry: 24 starting entries + 649 new
- Outcomes: 1,496 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 57 too vague, 15 failed (retried on the next start)
- Last 600 advisories Savant decided: 32% needed a new entry; Snap's confident matches agreed with Savant 89% of the time (n=149)
- Savant tokens: 55.4M in, 5.5M out ($8.26 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (73): Attacker data reaches an interpreter
- M017 (68): Object reference not checked against the caller (IDOR)
- N00001 (65): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (64): Request parameter reflected into HTML without context-aware encoding
- N00050 (40): State-changing action authorized only by ambient session credential
- N00074 (34): Persisted configuration label rendered as live HTML
- N00062 (31): Privileged endpoint omits caller permission check
- M018 (26): Server fetches an attacker-influenced URL (SSRF)
- N00223 (26): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00309 (21): Dangling delegation to an unclaimed third-party namespace
- N00018 (20): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00293 (18): Unbounded online credential guessing
- N00205 (17): Open redirect through an unvalidated destination parameter
- M003 (15): Invariant enforced only by the honest client
- N00312 (15): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00335 (15): Stored author content rendered unescaped in an administrative listing
- N00363 (14): Request parameter interpolated into executable script context
- N00034 (13): Special key in dynamic assignment reaches prototype accessor
- N00260 (13): Stored XSS through unescaped uploaded file or directory name
- M011 (12): Charged cost doesn't bound actual work

## Newest entries

- N00649 (under N00153) **Archive extraction preserves symlink entries for later file reads**: An attacker-supplied archive is extracted without validating entry types, so symbolic-link entries survive alongside regular files. A later stage enumerates the extraction directory and opens every path with ordinary file semantics, following those links, so files outside the directory that the process can read are copied into storage the attacker controls and can retrieve.
- N00648 (under M003) **Privacy-relevant state returned by the API but hidden only by the client**: A privacy-relevant attribute about one participant (for example whether a message was read, delivered, or seen) is stored and returned by the backend to another participant in an ordinary API response, but the official clients never render it, so the promise to keep it private is enforced only by the UI. Anyone who reads the raw response obtains the attribute. The same shape applies whenever a server-provided field is suppressed by the client rather than by the server.
- N00647 (under N00223) **Native entry point bypasses wrapper-only argument validation**: A native function is reachable directly while validation of its arguments exists only in the higher-level wrapper that normally calls it. An invalid argument leaves an object that the native implementation assumes is present absent, and the native code dereferences or indexes it, corrupting memory.
- N00646 (under N00001) **Client-supplied upload key becomes the stored file name**: An upload handler uses a request parameter as the destination name of the stored file instead of generating a name or checking the value against an allowlist. The client therefore chooses the filename written into an application-served directory, and an error path additionally exposes the absolute storage path.
- N00645 (under N00509) **Recovery link authenticates its bearer into the account that requested it**: A password-reset endpoint validates a recovery token and establishes an authenticated session for the account that owns the token before any new password is submitted. An attacker requests the reset for an account they control and delivers the link to a victim; opening it makes the victim's browser operate inside the attacker's account, so the victim's entries and actions are attributed to the attacker, who can then read them. The token is also not expired or rotated after use, so the link keeps granting this session.
- N00644 (under N00005) **Length of one object used as index into another**: An index is computed from the length of one string (a server-derived path) and applied to a different string supplied by an extension or callback. The two lengths are never compared, so when the supplied string is shorter, the access reads outside it. The byte read is used in a branch whose outcome can be returned to the caller or can terminate the process.
- N00643 (under N00005) **Multibyte decode reads past end of subject buffer**: A text matcher decodes a variable-length character from an attacker-supplied subject buffer and derives the number of bytes to consume from the character's leading byte without checking that those bytes remain before the buffer end. An incomplete final character therefore makes the decoder read past the allocation, by up to the encoding's maximum sequence width, which can crash the process or disclose adjacent memory.
- N00642 (under M024) **Upstream response header controls internal routing**: A reverse proxy exposes internal-only locations and treats a control header in an upstream response as an authoritative directive to serve one of them. When the upstream is attacker-controlled or attacker-influenced, the attacker names any configured internal location and the proxy fetches and returns it to the client, so the internal namespace becomes reachable through an ordinary proxied request.
- N00641 (under M011) **Variable-length stack array sized by untrusted element count**: A routine that hashes a list of elements first materializes the list in a temporary array whose length is the element count, declared as a variable-length array on the stack, and then zeroes the whole array. The element count comes from a parsed, attacker-supplied structure, while the only outer bound is a maximum serialized input size that is far larger than the thread stack. A compact input that packs many minimal elements therefore reserves more stack than the thread has, and the zeroing pass touches the guard page and terminates the process.
- N00640 (under N00285) **Mandatory copy initialization delegated to a removable hook**: An object-copy operation allocates a new object and delegates the transfer of internal state to a method that ordinary running code can remove or redefine. The copy path never verifies that the method ran, nor does it initialize the internal fields itself, so it returns an object whose pointer fields are null. Any later instance method invoked on the copy dereferences those null fields and terminates the process.
- N00639 (under M019) **Placeholder expansion trusts collection keys**: A parameter-expansion helper converts a collection bound to one prepared-statement placeholder into several placeholders by appending each element's key to the placeholder name. It assumes the collection is a plain list with numeric keys and never validates that the keys are integers, so a key containing SQL syntax becomes part of the generated placeholder name and can terminate or comment out the remainder of the statement.
- N00638 (under N00050) **Intent token accepted without effective validation**: A state-changing endpoint is nominally protected by a per-request anti-CSRF token, but the submitted token is never actually compared with the value issued to the session: an altered, truncated, or arbitrary value is accepted and the action is performed. Because the token check is only nominal, the ambient session cookie remains the sole authorization for the request, so a cross-site forged request submitted with the victim's cookie succeeds.
- N00637 **Local-file documents not isolated from each other by origin**: The browser's origin policy for the local-file scheme treats separate filesystem documents as mutually accessible, so script in one local file can read the rendered DOM of a frame that displays another local file, including files outside its own directory. The script can then transmit the extracted content to a remote endpoint, turning local file access into exfiltration.
- N00636 (under M002) **Unicode-normalized identifier bypasses a string-based domain restriction**: A domain or address restriction is enforced by comparing the submitted value as raw or ASCII-case-folded text, while a later component applies Unicode normalization or internationalized-name mapping that folds non-ASCII characters onto ASCII letters. A value that looks like a different domain to the check is therefore resolved or delivered as the restricted domain.
- N00635 **Identity-linking callback accepted cross-site without state binding**: An endpoint that completes linking of an external identity to the currently logged-in account accepts the identity provider's response parameters from any requester, with no CSRF token or per-session state value binding the response to the session that initiated the link. An attacker who runs the provider flow with their own identity replays the resulting callback request to a victim's browser, so the victim's account is bound to the attacker's identity. The attacker then authenticates through that identity and gains the victim's account.
