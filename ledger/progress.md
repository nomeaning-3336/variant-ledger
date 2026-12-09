# Ledger build progress

Updated 2026-12-09 14:36 UTC, round 37, phase B (Snap settles its confident matches).

- Advisories done: 4,823 of 33,448 (14.4%), 229 per hour this run, about 125 hours to go
- Registry: 24 starting entries + 1,311 new
- Outcomes: 4,264 decided by Savant, 135 settled by Snap, 301 decided by Claude Haiku, 123 too vague, 5 failed (retried on the next start)
- Last 600 advisories Savant decided: 24% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=8)
- Savant tokens: 328.1M in, 15.5M out ($40.57 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (212): Request parameter reflected into HTML without context-aware encoding
- M017 (143): Object reference not checked against the caller (IDOR)
- M019 (138): Attacker data reaches an interpreter
- N00001 (116): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (100): State-changing action authorized only by ambient session credential
- N00309 (73): Dangling delegation to an unclaimed third-party namespace
- N00223 (66): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (64): Privileged endpoint omits caller permission check
- N00074 (49): Persisted configuration label rendered as live HTML
- N00335 (46): Stored author content rendered unescaped in an administrative listing
- N00363 (45): Request parameter interpolated into executable script context
- M018 (44): Server fetches an attacker-influenced URL (SSRF)
- N00227 (43): Untrusted URL emitted as link target without scheme restriction
- N00312 (43): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00260 (41): Stored XSS through unescaped uploaded file or directory name
- N00293 (41): Unbounded online credential guessing
- N00205 (39): Open redirect through an unvalidated destination parameter
- N00547 (35): Persisted account setting rendered unescaped by a second surface
- N00018 (34): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00366 (34): Reflected parameter text rendered as trusted page content

## Newest entries

- N01311 (under N00287) **Throttle key ignores identifier normalization**: A per-identifier rate limit or lockout counter is keyed on the request value exactly as the attacker submits it, while the protected operation resolves that value through a parser that normalizes it (for example truncating at an embedded NUL byte, folding case, or canonicalizing Unicode or a trailing dot). Each spelling variant therefore receives a fresh allowance while still addressing the same protected account.
- N01310 **Deletion implemented as an identifier rewrite that stays authenticatable**: An account-deletion request is satisfied by rewriting the account's identifier (for example appending a marker to it) instead of removing the account record, its credential, or the records associated with it. The rewritten identifier combined with the unchanged credential still authenticates, and sensitive associated data such as billing history remains readable. The confirmation shown to the user states that the account and its data were deleted, so completion is reported for an operation that was never performed.
- N01309 (under M019) **Template preview compiles attacker content into evaluated source**: A preview or compile endpoint accepts user-supplied template content and hands it to a compilation routine that embeds it in generated source code (a heredoc string body inside a generated class and method) and evaluates that source with eval or an equivalent primitive. The content is not checked for the generated literal's terminator, so text containing the terminator, closing braces, arbitrary statements and a trailing comment breaks out of the generated structure and executes during evaluation.
- N01308 (under M019) **Exported content provider forwards caller-supplied SQL fragments to database methods**: An inter-process data interface (content provider) is exported, so any application on the same device can invoke its insert, delete, update and query operations. The implementation forwards caller-supplied selection strings and value maps directly into raw database methods, concatenating the selection into the statement instead of binding it, so the caller controls the executed SQL and can read or mutate the owning application's private database.
- N01307 (under M019) **Unescaped annotation interpolated into privileged daemon configuration template**: A generator renders the configuration of a privileged daemon from a template, interpolating user-controlled annotation values without escaping them for the configuration grammar. The attacker closes the intended directive value and appends directives of their own. Because that grammar includes file-reading directives and the daemon's own credentials sit on its filesystem, the injection becomes arbitrary file read and theft of a credential far more privileged than the attacker.
- N01306 **Dynamic-loader environment variable injects code into an unhardened process**: An executable is shipped without the platform's hardened-runtime/library-validation protection, so the dynamic loader honors environment variables that insert an attacker-supplied library into the process at startup. A local attacker who can make the victim application launch with those variables set gets the library's initializer executed with the application's identity, letting them act on its data and read its secrets.
- N01305 (under N00005) **Uninitialized converter memory exposes process secrets in generated media**: A native media converter builds an output rendition from a heap allocation it never initializes, so the rendition carries whatever occupied that memory, including the host process's secrets and other requests' data. The converter runs inside the application process rather than in an isolated worker, so the disclosure spans the whole address space, and the attacker retrieves it by repeatedly downloading the generated rendition.
- N01304 (under M003) **Authentication prompt not bound to the stored unlock key**: A key that decrypts persisted local data is written to a generic per-user credential store, so any process running in the same user session, or an administrator, can read it with an ordinary platform API call. The biometric or operating-system authentication prompt is invoked only by the application before it reads the key; the key is neither encrypted with nor released by that authentication, so the prompt can be skipped and the data still decrypted.
- N01303 (under M015) **Replay cache expires before a client-timestamped signature**: A request-signature scheme signs only part of the request (the body is not covered) and prevents replays by caching each signature for a fixed period. The timestamp that bounds a request's validity is supplied by the client, so a client clock ahead of the server keeps the timestamp valid after the cache entry expires. Within that gap the same signature is accepted together with an attacker-chosen payload.
- N01302 (under M010) **Expiry failure reported as success skips signature verification**: A capability or pre-signed URL authentication routine parses a client-supplied expiry timestamp and decides whether the link has expired. The expired branch returns no error instead of rejecting the request, so the caller takes the success path and never verifies the signature over the URL. An expired link carrying arbitrary or absent signature material is therefore treated as authenticated.
- N01301 (under N00363) **Duplicate parameter occurrences composed into one executable payload**: A request parameter is supplied more than once and the application reflects each occurrence into a different position of the same response document. A filter that evaluates occurrences one at a time sees only harmless fragments, while the browser concatenates them and the attacker uses the assembly language's comment syntax to neutralize the fixed text between the fragments, so the combined output is executable script in the application's origin.
- N01300 (under M016) **Integrity validation keyed to archive file while loader accepts mirroring directory**: An application validates the integrity of its application archive before running code from it, but the code loader also accepts a directory that mirrors the archive's internal structure as an application source. The validation covers the archive file, not the directory, so a crafted directory placed at the archive's location is loaded without ever being validated.
- N01299 (under N00223) **Anonymous action keeps actor identity for sibling renderers**: An action is presented as anonymous in the interface where it was performed, but the stored record still associates it with the actor. Another surface that renders the same record (permalink or notes view, activity or notification feed, export, API) resolves that association and displays the actor's name, avatar or profile link, so the anonymity exists only in one view rather than in the data.
- N01298 (under M024) **Confined code's exception object rendered as host HTML**: Untrusted code runs inside a confinement boundary (such as a sandboxed frame) and throws an attacker-shaped value. The privileged host that displays the error reads fields of that value (for example an html property) and inserts them into its own document as markup rather than text, so the confined code's data is parsed as executable content in the host origin and the boundary is escaped.
- N01297 (under N00747) **Unbounded recipient fan-out on a message endpoint**: A message-submission endpoint accepts an arbitrary number of recipient addresses in one request and performs delivery or queueing work for each address, with no limit on the count. A single small request therefore fans out into many outbound messages and consumes resources proportional to the list length. Because the messages come from the service's trusted sender identity, they also flood recipients' inboxes.
