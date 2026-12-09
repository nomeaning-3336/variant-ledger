# Ledger build progress

Updated 2026-12-09 09:57 UTC, round 34, phase B (Snap settles its confident matches). Stopped: reached the --until time.

- Advisories done: 4,232 of 33,448 (12.7%), 254 per hour this run, about 115 hours to go
- Registry: 24 starting entries + 1,194 new
- Outcomes: 3,780 decided by Savant, 41 settled by Snap, 301 decided by Claude Haiku, 110 too vague, 2 failed (retried on the next start)
- Last 600 advisories Savant decided: 23% needed a new entry; Snap's confident matches agreed with Savant 95% of the time (n=88)
- Savant tokens: 266.5M in, 13.8M out ($33.56 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-09T09:44:19+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (181): Request parameter reflected into HTML without context-aware encoding
- M017 (133): Object reference not checked against the caller (IDOR)
- M019 (126): Attacker data reaches an interpreter
- N00001 (110): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (91): State-changing action authorized only by ambient session credential
- N00309 (63): Dangling delegation to an unclaimed third-party namespace
- N00223 (60): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (57): Privileged endpoint omits caller permission check
- N00074 (46): Persisted configuration label rendered as live HTML
- M018 (41): Server fetches an attacker-influenced URL (SSRF)
- N00363 (38): Request parameter interpolated into executable script context
- N00227 (37): Untrusted URL emitted as link target without scheme restriction
- N00293 (37): Unbounded online credential guessing
- N00312 (37): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00205 (35): Open redirect through an unvalidated destination parameter
- N00335 (35): Stored author content rendered unescaped in an administrative listing
- N00018 (32): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00260 (30): Stored XSS through unescaped uploaded file or directory name
- N00034 (29): Special key in dynamic assignment reaches prototype accessor
- N00547 (29): Persisted account setting rendered unescaped by a second surface

## Newest entries

- N01194 (under M004) **Zero-capacity buffer underflows the terminator reserve**: A string-copy API takes a destination buffer and its capacity and reserves room for a terminator by computing capacity minus one in an unsigned type. When the capacity is zero and the buffer pointer is non-NULL (a legal combination, for example from a zero-size allocation), the subtraction wraps to the type's maximum, so the copy is bounded only by the attacker-controlled string length and the entire string is written past the allocation; the terminator store at the copied offset is out of bounds as well. The implementation checks the pointer for null but never treats zero capacity as a special case.
- N01193 **Inbound alias survives account deletion**: An account is issued a unique inbound email alias, and deleting the account removes only the account record, not the alias or its mail routing. Mail sent to the alias after deletion is still accepted and delivered to the former user, so an address that is supposed to stop existing remains a persistent contact path.
- N01192 **Embedded browser renders untrusted content with its process sandbox disabled**: A server-side reporting or rendering feature loads attacker-influenceable web content in an embedded browser engine that is launched with its process sandbox disabled so it can run in the deployment. The engine still executes the page's script, and the bundled engine version is susceptible to publicly available remote code execution exploits, so any route that points the renderer at attacker-controlled script (HTML injection, cross-site scripting, or an open redirect) escalates to code execution with the reporting service's privileges.
- N01191 **Container-typed request field persisted as null crashes shared client view**: A write endpoint binds a caller-supplied field without enforcing its runtime type, so a container value submitted for a scalar field is stored as null instead of the expected string. Clients that render the stored record assume a non-null scalar and dereference it, so one accepted request persistently breaks the shared view for every participant.
- N01190 (under N00637) **Wildcard cross-origin header on local-file scheme responses**: Responses for the local-file scheme carry a wildcard cross-origin header, so any document that performs a CORS-enabled fetch of a local file is authorized to read its content. A CORS-enabled consumer such as an HTML import can then pull local files into an attacker-controlled document, even though the same-origin policy is expected to keep local files isolated.
- N01189 (under N00293) **Brute-force protection armed only by a handler-set failure flag**: An endpoint is declared brute-force protected, but the enforcement layer records an attempt, adds its delay, and triggers lockout only when the handler explicitly marks the response as a failed attempt. A handler that omits the mark on some or all of its failure paths is still covered by the declaration, yet its failures never reach the counter, so repeated guessing is neither slowed nor locked out and the protection is dead code despite appearing configured.
- N01188 (under M017) **Authentication token minted for caller-supplied account identifier**: An authenticated auxiliary endpoint accepts an account identifier from the request and mints a bearer authentication token for that account without checking that the identifier belongs to the caller. A login endpoint then accepts that token together with the victim's username or identifier, so the attacker obtains a session as the victim.
- N01187 **One-time bearer credential stored without expiration**: A one-time bearer credential that is meant to be redeemed immediately after issuance is persisted and later validated without any expiration time. The server accepts it indefinitely, so a copy obtained by an attacker remains exchangeable for access long after the intended window, and the credential space can be probed for as long as the codes stay valid.
- N01186 (under N00044) **Cross-site planted stored markup executes in a later detail view**: A state-changing endpoint that saves a record's free-text field is authenticated only by the ambient session cookie, so a page on another origin can auto-submit the form and the attacker stores markup inside the victim's account without holding any account of their own. The persisted value is later emitted into HTML without context-aware encoding in a detail view, so the stored markup is parsed as live content and executes in the victim's origin.
- N01185 (under M024) **Exported file-sharing provider maps filesystem root**: A content provider reachable by other applications maps caller-supplied URI paths onto the filesystem with a base that is the filesystem root or an ancestor of the directory it is meant to share, so a crafted URI addresses any file the application can read, including private databases. The application resolves the URI as its own, and a downstream consumer copies the opaque stream into a public directory from which other applications can retrieve it.
- N01184 **Federated login overwrites user-edited profile attributes**: Each successful federated login copies attributes asserted by the identity provider, such as display or full name, onto the local account record without checking whether the user has edited that field locally. The user's own profile changes are therefore silently reverted by the next third-party authentication.
- N01183 (under M017) **Access-filtered reference picker enforced only in the client**: A rich-text field accepts references to other objects by identifier, and the picker or autocomplete offers only objects the caller may access. The server that stores the field resolves any identifier present in the submitted body and renders the referenced object's summary (number, owner name, contact address, image) into the stored comment, without applying a per-object access check to each reference. A user whose role is limited to one record type therefore reads fields of record types they cannot open directly.
- N01182 (under N00963) **Cached variable pointer retyped by callback**: A native routine creates a variable in the active symbol table, caches a raw pointer to its value without taking a reference, and then invokes attacker-controlled callback code. The callback reassigns or unsets that variable, so the cached pointer now addresses a value of a different type (or freed memory), while later native code keeps applying accessors for the original type without revalidating existence and type. The result is type confusion that can become memory corruption or arbitrary code execution.
- N01181 (under M019) **Request parameter evaluated as server-side expression with host access**: A request parameter is interpolated into a server-side expression that an expression engine evaluates. The expression syntax exposes host object navigation, class lookup and method invocation, so attacker text is executed as code in the server process rather than treated as data.
- N01180 **Sensitive upload cache outlives content deletion**: Media that a user pastes or uploads is written in plaintext to a local temporary upload directory, and the cleanup performed when the originating message or conversation is deleted does not remove every stored file. Residual copies remain readable on disk after the user believes the content is gone, so the deletion operation covers only some artifacts and leaves others in an unencrypted cache.
