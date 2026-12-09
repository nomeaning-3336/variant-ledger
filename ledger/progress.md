# Ledger build progress

Updated 2026-12-09 20:05 UTC, round 42, phase B (Snap settles its confident matches).

- Advisories done: 5,785 of 33,448 (17.3%), 188 per hour this run, about 147 hours to go
- Registry: 24 starting entries + 1,512 new
- Outcomes: 5,068 decided by Savant, 265 settled by Snap, 301 decided by Claude Haiku, 151 too vague, 43 failed (retried on the next start)
- Last 600 advisories Savant decided: 24% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=14)
- Savant tokens: 444.8M in, 18.5M out ($53.74 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (255): Request parameter reflected into HTML without context-aware encoding
- M017 (174): Object reference not checked against the caller (IDOR)
- M019 (158): Attacker data reaches an interpreter
- N00001 (131): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (116): State-changing action authorized only by ambient session credential
- N00309 (88): Dangling delegation to an unclaimed third-party namespace
- N00223 (75): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (72): Privileged endpoint omits caller permission check
- N00312 (57): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00335 (57): Stored author content rendered unescaped in an administrative listing
- N00363 (55): Request parameter interpolated into executable script context
- N00227 (51): Untrusted URL emitted as link target without scheme restriction
- M018 (50): Server fetches an attacker-influenced URL (SSRF)
- N00074 (49): Persisted configuration label rendered as live HTML
- N00205 (47): Open redirect through an unvalidated destination parameter
- N00260 (47): Stored XSS through unescaped uploaded file or directory name
- N00547 (45): Persisted account setting rendered unescaped by a second surface
- N00293 (43): Unbounded online credential guessing
- N00215 (40): Framing character in attacker value splits an output record
- N00366 (37): Reflected parameter text rendered as trusted page content

## Newest entries

- N01512 (under M007) **URL-rewriting filter covers only an enumerated scheme set**: A sanitizer or privacy proxy meant to neutralize every URL in attacker-authored markup rewrites only the schemes on a fixed list (for example http, https and cid), passing all other schemes and scheme-less relative references through unchanged. The consuming browser still fetches the unhandled forms, so content the filter never inspected reaches attacker or internal destinations directly, outside the proxy and the content security policy that were supposed to bound it.
- N01511 (under N00312) **Sensitive uploaded document served without access control**: A document carrying personal data is uploaded to a web server and stays retrievable at its address by any client, with no authentication or authorization applied to the file. The exposure is an access-control configuration of the deployment rather than a flaw in the serving code, so the data reaches anyone who knows, guesses or indexes the URL.
- N01510 (under M004) **Signed length-plus-scale sum overflows negative at memory-fill**: A heap buffer is sized from attacker-controlled length and scale values, and the zero-initialization byte count is recomputed as their sum in fixed-width signed integer arithmetic. That sum overflows to a negative value, which the memory-fill routine receives as an unsigned size, so it writes far beyond the allocation and corrupts adjacent heap memory.
- N01509 (under M003) **Read-only role restriction enforced only by client-side control state**: A management interface renders a privileged settings form to a user whose role grants only read access, marking the inputs readonly or disabled so the save path appears unavailable. The endpoint that persists the form authorizes the request by authentication or a coarser administrative role instead of the write permission for that resource, so a holder of the read-only role who removes the client-side restriction or replays the request performs the privileged change.
- N01508 (under N00367) **Served filesystem metadata enumerates unlinked files**: A hidden attribute-store file that the operating system's file manager writes into every directory is deployed together with static web content and served like an ordinary file. That file records the directory's entry names, so resources meant to be reachable only by exact path (installer packages, license material, certificates, configuration scripts) become enumerable by an unauthenticated requester. The exposure exists because the server applies no denial rule to dot-prefixed metadata artifacts.
- N01507 (under M009) **Mail relay re-originates forwarded messages under its own trusted identity**: A mail forwarding or aliasing service delivers messages by re-composing them with its own template and rewriting the sender header to its own domain, which invalidates the original DKIM and ARC signatures. The receiving side then authenticates the message as originating from the intermediary's high-reputation domain rather than from the claimed sender, so forged mail that would otherwise be rejected or quarantined is accepted into the victim's inbox.
- N01506 (under N00205) **Post-authentication redirect to a session-stored attacker-supplied destination**: A redirect destination taken from a request (for example a return/next link) is persisted in the user's session instead of being validated against trusted locations at the moment it is followed. After the user authenticates, the stored value is used to send the user agent onward, so the attacker chooses where the freshly authenticated user goes, and a malformed value can also make the server fail while handling the redirect (observed as a bad-gateway error page) rather than producing a safe redirect.
- N01505 (under N00316) **Media manifest external-reference resolution**: A media conversion pipeline parses an attacker-supplied playlist or manifest that names external resources and resolves those references with the service's own filesystem or network access. The resolved content is incorporated into the generated preview or output, so local files or internal destinations the attacker cannot reach directly become readable.
- N01504 (under M002) **Omitted parameter enables outbound lookup by default**: An optional request parameter controls whether a search is also forwarded to an external lookup service. The client omits the parameter because the user only asked for a local search, while the server treats its absence as 'lookup enabled' and sends the search term off the deployment. The client's model of the default and the server's actual default disagree, so a privacy-relevant outbound request happens without user intent.
- N01503 (under N00082) **Trailing space in upload filename bypasses executable-extension denylist**: An upload handler decides whether a file may be stored by matching a denylist of executable extensions against the client-supplied filename exactly as received. The serving platform strips trailing spaces and dots from the final path component before resolving it to the stored file, so a script whose executable extension is followed by a space passes the check while being stored, served and executed as that executable extension.
- N01502 (under N01024) **Privileged-origin session restore executes script-scheme URL enabled by referrer leak**: A privileged internal origin keeps a secret-bearing page URL, and an intermediate page that opens external content omits a referrer policy, so the full internal URL including the secret is sent to the external site in the Referer header. The external site then supplies a script-scheme URL that a session-restoration path accepts without validating its scheme, so the script executes with the privileged origin's authority.
- N01501 (under M004) **Out-of-range time components formatted without validation**: A native routine converts an attacker-controlled time value into text using calendar fields derived from unbounded numeric components, without validating those fields against the ranges its formatter assumes. Extreme or special values therefore make the formatter read or write outside its intended buffer, producing intermittent crashes and strings that extend outside memory.
- N01500 (under M024) **Authorization failure reported after privileged side effect**: A state-changing interface performs and persists a privileged operation before, or independently of, the permission check that is supposed to guard it. The check then fails and the caller receives an access-denied error, but the committed change is not rolled back. The denial therefore exists only in the response, while the operation has already executed for a caller who lacks the required permission.
- N01499 (under M024) **Web-initiated popup reaches privileged internal URL scheme**: Untrusted web content causes a navigation to a privileged internal URL scheme that is reserved for trusted browser pages by opening a popup with the opener-severing attribute. The navigation policy fails to distinguish this web-initiated popup from trusted browser UI, so the privileged document is loaded in a context reachable from web content, violating origin isolation and exposing privileged capabilities.
- N01498 (under N00540) **TLS certificate served outside its validity period**: A TLS endpoint serves its content with a certificate whose validity window does not include the current time (expired or not yet valid), so clients cannot authenticate the server's identity. User agents answer with an interstitial warning that users are conditioned to dismiss, after which session-bearing traffic flows over a channel that an on-path attacker can intercept or modify.
