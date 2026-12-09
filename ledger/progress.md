# Ledger build progress

Updated 2026-12-09 17:31 UTC, round 40, phase B (Snap settles its confident matches).

- Advisories done: 5,411 of 33,448 (16.2%), 212 per hour this run, about 132 hours to go
- Registry: 24 starting entries + 1,434 new
- Outcomes: 4,756 decided by Savant, 213 settled by Snap, 301 decided by Claude Haiku, 141 too vague, 17 failed (retried on the next start)
- Last 600 advisories Savant decided: 25% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=12)
- Savant tokens: 397.7M in, 17.3M out ($48.41 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (239): Request parameter reflected into HTML without context-aware encoding
- M017 (164): Object reference not checked against the caller (IDOR)
- M019 (155): Attacker data reaches an interpreter
- N00001 (124): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (105): State-changing action authorized only by ambient session credential
- N00309 (86): Dangling delegation to an unclaimed third-party namespace
- N00223 (70): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (67): Privileged endpoint omits caller permission check
- N00335 (54): Stored author content rendered unescaped in an administrative listing
- N00312 (52): Sensitive service reachable from untrusted networks with anonymous access enabled
- M018 (50): Server fetches an attacker-influenced URL (SSRF)
- N00074 (49): Persisted configuration label rendered as live HTML
- N00227 (49): Untrusted URL emitted as link target without scheme restriction
- N00363 (49): Request parameter interpolated into executable script context
- N00260 (46): Stored XSS through unescaped uploaded file or directory name
- N00205 (45): Open redirect through an unvalidated destination parameter
- N00293 (43): Unbounded online credential guessing
- N00547 (43): Persisted account setting rendered unescaped by a second surface
- N00366 (37): Reflected parameter text rendered as trusted page content
- N00018 (36): Catastrophic backtracking in pattern matching on attacker-controlled input

## Newest entries

- N01434 (under N00081) **Security field silently excluded from a signed capability**: A caller validates a security-relevant value (size, media type, digest) and asks a signing component to bind it into a signed capability such as a presigned URL or token. The component's internal denylist silently omits that field from the signed set, so the capability enforces nothing about it and the client can submit a different value than the one approved. The omission is invisible: no error is returned and the generated capability looks correct.
- N01433 (under N00459) **Self-aliased container mutation reallocates the source buffer**: A container mutation takes a source or replacement collection that may be the same object as the destination. The implementation caches a pointer to the source elements, then grows the destination's storage for the combined size, which reallocates and frees the shared buffer that the source pointer still addresses. The copy loop reads freed elements as valid values, and type dispatch or a write barrier dereferences one as an object pointer, crashing the process.
- N01432 (under N00156) **Conditional informational notice discloses hidden object state**: A page renders an informational notice only when the target organization has a non-public component, so the presence or absence of the notice reveals a hidden attribute to any viewer. The notice is ordinary UI text, but its conditional rendering is an existence oracle for state the viewer is not authorized to know.
- N01431 (under N00165) **Partial formatted parse treated as complete leaves unwritten output gaps**: A multi-field formatted parse is accepted when its conversion count is merely nonzero, so a record that supplies only the leading field is treated as fully parsed. The variable for the missing field keeps its value from a previous record, and the output cursor still advances by the length of the raw record plus a separator, leaving regions of the output buffer that were never written. The buffer is then transmitted or otherwise exposed, so residual stack contents from earlier operations are disclosed.
- N01430 (under M019) **Stored value compiled as client-side template expression**: A user-controlled value is persisted and later rendered by a client-side template engine that interprets delimiter syntax (for example double curly braces) as an expression instead of literal text. The engine evaluates the stored value in the browser, so attacker-authored text becomes markup or script in the application's origin.
- N01429 (under N00776) **In-band key update overwrites the out-of-band trust anchor**: A client establishes the peer's public key from an out-of-band channel (a QR code carrying the key and a nonce), but the handler for an in-band acknowledgment message also accepts a public-key field and assigns it to the active receiver key unconditionally. That message is neither authenticated under the established key nor compared with the out-of-band value, so an on-path attacker who substitutes their own key in it becomes the endpoint of the key agreement and can decrypt, relay and modify all subsequent traffic.
- N01428 (under M008) **Truncated link display hides the real navigation target**: A messaging or social interface shortens long URLs for display at a fixed character count, so the visible text shows only the leading trusted origin while the path, query string and redirect parameters stay hidden. The recipient judges the link by the shown prefix, but activating it follows the complete URL, which can leave through a redirect parameter on that trusted origin and continue to attacker content that harvests credentials or obtains third-party app authorization.
- N01427 (under N00154) **Partial masking of an embedded identifier leaves an authenticating fragment**: A sensitive personal identifier is captured inside an image embedded in a shared artifact (a presentation slide carrying a screenshot of live data) and the redaction applied to it masks only part of the value. The surviving fragment is distributed to every reader of the artifact and, combined with other disclosed identifying data such as a full name, is accepted as a secondary credential by external web portals. The mask is treated as sufficient redaction even though what remains is still an authenticating value.
- N01426 (under N00237) **Continuation-level index overruns heap entry array**: A parser of an attacker-supplied magic or configuration file counts repeated leading prefix characters to derive an entry's nesting or continuation level and uses that level to index or advance within a heap-allocated array of parsed entries without validating it against the array's allocated capacity. A line made only of prefix characters and no entry body drives the write past the allocation, corrupting heap metadata that surfaces later as a crash inside an unrelated allocation.
- N01425 (under M024) **Native-code loading interface left outside a permission model**: A process-level permission model blocks one native-code path, such as addons, but leaves another built-in interface that loads arbitrary native code, for example a cryptographic provider or engine. The loaded code runs in-process with full native capabilities, so it can bypass or disable the permission model and the restricted script effectively elevates its own privileges.
- N01424 (under M024) **Named pipe instance squatting enables local man-in-the-middle**: A local IPC server creates a named pipe whose security descriptor does not restrict which local users may create additional server instances for the same pipe name. An unprivileged local user creates a competing server instance, waits for a client to connect, and then connects to the legitimate server as a client, relaying messages while reading and potentially modifying them.
- N01423 **Accept loop not re-armed after peer-triggered error**: An asynchronous accept handler posts the next accept operation only inside its success branch. A connection aborted by the peer before the handler runs (a TCP reset immediately after the handshake) delivers an error to the handler, which logs it and returns, so the listener is never re-armed and the service silently stops accepting connections. The triggering error is transient and remotely induced, but its effect is permanent.
- N01422 (under M008) **Automatic update bypasses capability-change consent**: An automatic update replaces an installed component with a version whose declared capability set exceeds the set the user approved. The update path neither compares the old and new capabilities nor disables the component for re-approval, so the new version runs with expanded privileges under the original consent.
- N01421 (under N00227) **Mixed-case script scheme bypasses textual URL scheme validation**: A stored, user-controlled URL is emitted as a link target and is restricted only by textual checks on the raw string: scheme names are blocklisted with case-sensitive matching, and an allowed scheme must merely appear somewhere in the value. The browser's URL parser treats schemes case-insensitively and, for a script scheme, parses the remainder as JavaScript where // or /* */ comments hide the allowed-scheme text, so the mixed-case script URL passes validation and executes when the link is activated.
- N01420 (under N00154) **Exception trace argument redaction keyed on method name**: When an exception escapes a request handler, the framework serializes each stack frame together with the arguments it was called with and writes that to the log. Suppression of sensitive arguments is decided from a list of method names instead of from the arguments themselves, so a password passed to any method absent from the list is logged verbatim, and a chained exception repeats the same frame and value a second time.
