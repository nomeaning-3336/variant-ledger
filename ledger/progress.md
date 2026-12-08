# Ledger build progress

Updated 2026-12-08 22:48 UTC, round 20, phase A (Savant decides every advisory).

- Advisories done: 1,460 of 33,404 (4.4%), 174 per hour this run, about 183 hours to go
- Registry: 24 starting entries + 526 new
- Outcomes: 1,110 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 49 too vague, 9 failed (retried on the next start)
- Last 600 advisories Savant decided: 35% needed a new entry; Snap's confident matches agreed with Savant 89% of the time (n=148)
- Savant tokens: 33.7M in, 3.8M out ($5.27 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (66): Attacker data reaches an interpreter
- N00001 (57): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (56): Object reference not checked against the caller (IDOR)
- N00044 (48): Request parameter reflected into HTML without context-aware encoding
- N00050 (30): State-changing action authorized only by ambient session credential
- N00074 (29): Persisted configuration label rendered as live HTML
- M018 (24): Server fetches an attacker-influenced URL (SSRF)
- N00223 (21): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (20): Privileged endpoint omits caller permission check
- N00018 (17): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00293 (14): Unbounded online credential guessing
- N00205 (13): Open redirect through an unvalidated destination parameter
- M003 (12): Invariant enforced only by the honest client
- M011 (12): Charged cost doesn't bound actual work
- M004 (10): Unbounded arithmetic reaches a special value
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- N00260 (10): Stored XSS through unescaped uploaded file or directory name
- N00312 (10): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00335 (10): Stored author content rendered unescaped in an administrative listing

## Newest entries

- N00526 **Named element shadows a built-in global function (DOM clobbering)**: Attacker-controlled markup is inserted into a document, and elements carrying name (or id) attributes become named properties on document or window that are resolved before the built-ins. A named element therefore shadows an existing function such as write or getElementById, and code that later invokes that property calls the element instead of the function, raising an exception or wedging the client.
- N00525 **Executable script included from a lower-trust origin**: A privileged application loads executable script from a separate origin that the same organization owns but hosts and maintains with a weaker security posture. An attacker who compromises that origin modifies the served script, which then executes in the privileged application's origin with the session of every viewer, including administrators, so the assumed isolation between the sites does not hold.
- N00524 **Default server sample files reachable in the document root**: Web server software ships sample and documentation files in well-known directories under the document root, and a deployment that neither removes nor restricts them serves them to anyone who requests the known path. The returned content identifies the server software and its default configuration, giving an attacker reconnaissance material for choosing further attacks.
- N00523 (under M007) **Local-file policy bypassed by alternate namespace path spelling**: A local-file access policy classifies a caller-supplied navigation target by recognizing a limited set of canonical filesystem URL forms. The same target can be written in an alternate host path spelling (a device or UNC namespace form with mixed separators) that the policy does not classify as local, while the host path resolver still resolves it to the local filesystem. The navigation therefore opens local files or directories that the policy is meant to deny.
- N00522 (under N00154) **Recovery credential handed to the requester in the HTTP exchange**: A password-recovery endpoint generates (or accepts) the credential that will control an account and includes it in the HTTP request/response exchange with the party that submitted the recovery form, instead of delivering it only to the account's verified contact channel. The requester, who has proven at most knowledge of an identifier and a challenge answer, therefore obtains working credential material for the account.
- N00521 (under M011) **Zero-size repeated element bypasses memory-based expansion limit**: A pattern compiler expands a repetition operator by instantiating its operand once per repetition count, while the resource guard meant to bound that expansion is keyed to allocated memory. When the repeated sub-expression is empty it allocates nothing, so arbitrarily large counts pass the guard uncharged, and repetitions nested inside repetitions multiply the expansion counts of their inner operands, making compile time exponential in pattern length while memory consumption stays flat.
- N00520 (under N00154) **Credentials carried in URL query string**: An authentication endpoint accepts the account identifier and secret as URL query parameters, so the credential becomes part of the request target instead of the message body. URL-bearing stores and forwarders such as browser history, bookmarks, access logs, proxies and Referer headers retain and redistribute the value, exposing the credential to parties that never see a body-carried secret.
- N00519 **Credential change keeps the old secret valid and notifies no one**: A password-change flow accepts the account's current password as the new password and performs no reuse check, so a leaked or previously used secret stays valid after the user believes it was rotated. The same flow also sends no notification to the account's verified contact address when the password is changed, including changes made with a recovery token, so a takeover through a stolen token or mailbox leaves the legitimate owner unaware and without a chance to remediate.
- N00518 (under M007) **Host allowlist bypass via authority delimiters and backslash separators**: A feature fetches a user-supplied URL but only after checking it against a trusted-host allowlist. The URL is crafted with userinfo separators (`@`), a port colon and backslashes, so the validator's parse of the authority yields the trusted host while the HTTP client's parse yields an attacker-controlled or internal host, and the client connects to the latter.
- N00517 (under N00207) **Long-lived connection outlives its authorizing credential**: A long-lived interactive channel (such as a web terminal) is authenticated once when it is established, and messages carried over it are never re-checked against the lifetime of the session or token that authorized it. When that credential expires or the user's web session ends, the channel keeps accepting and executing messages, so access persists past logout or expiry.
- N00516 (under N00005) **Unchecked embedded message length copied and forwarded as memory disclosure**: A handler parses a container message made of elements, each of which embeds a length-prefixed message. It trusts the embedded message's declared length to size a copy from the receive buffer and forwards the result onward, without checking that length against the bytes actually present in the element. The copy therefore reads past the end of the element into adjacent heap memory, and that memory is delivered to the destination chosen by the sender.
- N00515 (under M007) **Cross-origin response read through plugin MIME sniffing**: A response carrying sensitive data is served with a missing or generic media type and without anti-sniffing protection. A cross-origin consumer such as a browser plugin or legacy loader ignores the declared type and sniffs the body into a data format it exposes to script, so attacker content on another origin reads data the same-origin policy was meant to protect.
- N00514 (under N00062) **Setup-mode privilege inferred from client-controlled header**: A handler that creates accounts grants administrator rights when it believes the request comes from the initial setup form, deciding that by matching the client-supplied Referer header instead of server-side state such as whether any account already exists. The handler is also reachable by ordinary authenticated users, so setting the header on a normal request yields an administrator account.
- N00513 (under M023) **Concurrent join creates duplicate membership that removal cannot clear**: Join requests for the same principal are processed without an atomic uniqueness check, so parallel requests each insert a membership record. The removal path does not reconcile the duplicates, so the member remains in the group even when the member or group leader tries to remove them.
- N00512 (under N00223) **Sharded work distribution bypasses namespace confinement**: A controller is configured to act only on objects in an allowed set of namespaces, but an optional sharding layer assigns objects to worker instances and enqueues them for reconciliation without consulting that allowlist. Objects created or updated outside the allowed set are therefore processed as if they were in scope, and the controller's privileges are exercised on their behalf.
