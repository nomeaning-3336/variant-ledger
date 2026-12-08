# Ledger build progress

Updated 2026-12-08 20:18 UTC, round 18, phase A (Savant decides every advisory).

- Advisories done: 1,169 of 33,404 (3.5%), 94 per hour this run, about 343 hours to go
- Registry: 24 starting entries + 441 new
- Outcomes: 826 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 42 too vague, 1 failed (retried on the next start)
- Last 600 advisories Savant decided: 42% needed a new entry; Snap's confident matches agreed with Savant 88% of the time (n=162)
- Savant tokens: 20.3M in, 2.8M out ($3.45 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (58): Attacker data reaches an interpreter
- N00001 (52): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (42): Object reference not checked against the caller (IDOR)
- N00044 (39): Request parameter reflected into HTML without context-aware encoding
- N00074 (25): Persisted configuration label rendered as live HTML
- M018 (21): Server fetches an attacker-influenced URL (SSRF)
- N00050 (20): State-changing action authorized only by ambient session credential
- N00018 (16): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00062 (16): Privileged endpoint omits caller permission check
- M011 (12): Charged cost doesn't bound actual work
- N00223 (11): Protection applied on one entry point to an operation but missing on a sibling entry point
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- N00205 (10): Open redirect through an unvalidated destination parameter
- N00056 (9): Template sandbox does not isolate the host runtime
- M003 (8): Invariant enforced only by the honest client
- M004 (8): Unbounded arithmetic reaches a special value
- M021 (8): Identifier validated by prefix or substring
- N00034 (8): Special key in dynamic assignment reaches prototype accessor
- M020 (7): Cache key omits an input that changes the response

## Newest entries

- N00441 **Outdated bundled document renderer with known script-execution flaw**: An application bundles a third-party document-rendering library at a version carrying a publicly known vulnerability that lets script embedded in a document execute. Attacker-supplied documents are rendered in the application's origin, so the embedded script runs with the viewer's session and can reach page data and same-origin resources.
- N00440 (under M016) **Scoped administrator edits a member's global identity attribute**: A management surface for a container (team, group, leaderboard, project) lets a container administrator edit a member's display attributes, but the edited field is persisted on the member's global account or profile record instead of on the membership. Authority over the container is thereby treated as authority over the member's identity, so the caller changes another user's profile without their knowledge.
- N00439 (under N00154) **Picked directory path returned relative to a broader base**: A file-selection API that accepts a whole directory computes each selected file's relative path against a base directory above the one the user chose (the profile or home root) instead of against the chosen directory itself. Ancestor directory names, including the operating-system account name, are therefore handed to web content as part of the path string, so an ordinary folder selection discloses the user's identity.
- N00438 (under M019) **Log content served as active HTML**: Attacker-influenced request data is written into an application log without neutralization, and the log export or download endpoint delivers the file as HTML (an HTML media type or a filename the browser renders as a document). An incomplete filter, such as wrapping lines in an HTML comment, can be escaped with a comment terminator, so markup embedded in a logged header, URL or form value becomes live content when an administrator opens the log, executing script with the administrator's session.
- N00437 (under M017) **Shared upload namespace keyed by client-supplied name**: An upload endpoint stores files in a shared object-storage namespace under a key derived solely from the client-supplied filename, with no per-uploader prefix and no ownership check on the key. Another authenticated user who learns or guesses that filename uploads a file with the same name, and the storage write replaces the existing object, so the URL previously handed to the first user now serves attacker content.
- N00436 (under N00005) **Sample import overruns decoder buffer**: A native image decoder allocates a buffer for decoded sample data from one set of values declared in the image container, then a shared sample-import routine walks that buffer using a channel count, stride or sample depth taken from a different declaration. When the declarations disagree, the per-sample read advances past the end of the allocation, and because decoding runs in-process the decoder crashes or corrupts adjacent memory.
- N00435 **Outdated release with publicly known vulnerabilities**: A deployed service runs a release older than the current one, and that release is documented to contain publicly known vulnerabilities. The version is observable from outside, so an attacker can match the deployment to published exploits; the exposure is the union of every flaw fixed in later releases rather than a single demonstrated bug.
- N00434 (under M007) **Path-derived request URL allows scheme-relative origin switch**: Client-side code builds a request URL by resolving a user-influenced path, such as the current location's path, without rejecting authority delimiters. A path beginning with two slashes is interpreted by the URL parser as a scheme-relative reference, so the request is sent to an attacker-chosen host while the code still treats it as a same-origin call. Any credential or anti-CSRF token attached to that request is disclosed to the attacker.
- N00433 (under M024) **Self-registered account reaches an execution console**: A reachable service allows anyone to create an account, and the authenticated role it grants can open an administrative scripting or execution console that runs code inside the service process. Registration therefore converts an unauthenticated outsider into host-level code execution, from which credentials stored for the service account are readable and usable against other systems.
- N00432 (under M007) **Encoded NUL bypasses URL redirect validation**: A URL-safety check meant to keep redirects from reaching untrusted destinations is bypassed by a destination containing a percent-encoded NUL. The NUL is handled differently by the check and by the component that performs the navigation, so the value that passes validation resolves to an attacker-chosen external site.
- N00431 (under M016) **Child resources ride a parent move past destination authorization**: A move, transfer or re-parent operation relocates an object into a container and carries its nested child resources along. Authorization is evaluated only for the parent operation, or in the source container where the caller has full rights, so the child resource's own create or upload permission is never re-checked in the destination container. The caller thereby obtains a child object in a container where direct creation of that child would be denied.
- N00430 (under M004) **Format width overflow to negative write bound**: A formatted-output routine computes the bytes needed for one conversion from an attacker-chosen width. That computation overflows in a fixed-width signed integer to a negative value, and the buffer-growth check only tests against the upper bound, so a negative length never triggers a resize; it is then converted to the unsigned size argument of the formatted write, which writes far past the allocation. When the underlying write fails it returns a negative count that is added to the output offset, moving the cursor backwards, so later writes corrupt memory before the buffer and the resulting string length exposes adjacent memory.
- N00429 (under M024) **Page-message bridge dispatches attacker-selected method on privileged object**: A web page can send a message through an injected page bridge, and the privileged background handler resolves an attacker-supplied method path against an internal service object and invokes the named method with attacker-supplied arguments. The handler validates neither the message source nor the selected method against an allowlist, so internal methods that perform authenticated network requests are reachable from page script. Because the request executes in the privileged context, it carries the extension's ambient cookies and attacker-chosen request options to an arbitrary destination.
- N00428 (under M002) **Embedded NUL truncates a match pattern at the native boundary**: A string used as a wildcard or glob pattern contains an embedded NUL. The matching routine treats NUL as end-of-string, so the effective pattern is only the prefix before it; a pattern that visually requires a suffix or delimiter actually matches the prefix alone.
- N00427 (under N00309) **Lapsed identifier reclaimed under trusted references**: A globally unique name that the victim's content, links or identity depend on (a domain registration, a social-media handle) lapses or is deleted, so the naming authority considers it available to anyone. An attacker who registers the released name controls whatever is served or posted at that identifier, while trusted pages, profiles and emails still reference it as the victim's.
