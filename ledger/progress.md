# Ledger build progress

Updated 2026-12-08 14:52 UTC, round 3, phase A (Savant decides every advisory).

- Advisories done: 150 of 26,295 (0.6%), 170 per hour this run, about 154 hours to go
- Registry: 24 starting entries + 91 new
- Outcomes: 149 decided by Savant, 0 settled by Snap, 1 too vague, 0 failed (retried on the next start)
- Last 150 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 89% of the time (n=35)
- Savant tokens: 0.6M in, 0.5M out ($0.29 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (16): Attacker data reaches an interpreter
- N00001 (8): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (5): Object reference not checked against the caller (IDOR)
- M024 (5): Privileged interface reachable by untrusted callers
- N00024 (4): Compromised publisher identity ships code under a trusted name
- M018 (3): Server fetches an attacker-influenced URL (SSRF)
- N00010 (3): Code or resource fetched over an unauthenticated channel
- N00018 (3): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00044 (3): Request parameter reflected into HTML without context-aware encoding
- M007 (2): Parser differential
- M011 (2): Charged cost doesn't bound actual work
- N00009 (2): Client-controlled forwarding header trusted as peer identity
- N00013 (2): Name-based access policy bypassed through alias or indirection
- N00020 (2): Predictable shared temporary path pre-created by an attacker
- N00027 (2): Unbounded request body buffered before size validation
- N00034 (2): Special key in dynamic assignment reaches prototype accessor
- N00050 (2): State-changing action authorized only by ambient session credential
- M003 (1): Invariant enforced only by the honest client
- M020 (1): Cache key omits an input that changes the response
- M021 (1): Identifier validated by prefix or substring

## Newest entries

- N00091 (under M011) **Eager allocation from peer-declared length prefix**: A protocol reader parses a length prefix supplied by the remote peer and immediately allocates a buffer of that size before any payload bytes arrive or are validated. No maximum is enforced at that point by default, so a single tiny response declaring a huge length exhausts the process's memory. The allocation is driven by the attacker's declared number, not by data actually sent.
- N00090 (under M016) **Permission checked at open, not at use**: A permission model checks access when a resource is opened, but state-changing operations exposed as methods on the resulting handle are not re-checked against the permission they require. A handle acquired with weaker access (read-only) still performs mutations such as changing file timestamps, so a caller denied write permission can modify files through the handle. The equivalent path-based function for the same operation correctly demands the stronger permission, showing the check is attached to one entry point rather than to the operation.
- N00089 (under M018) **Unvalidated media reference fetched as path or URL**: A document can link media through a relationship target instead of embedding the bytes. When an export path with image embedding enabled resolves that target, it passes the value to a generic fetch primitive that accepts both filesystem paths and URLs, without checking the scheme, host, or path, and a failed content-type probe is replaced by a default type rather than aborting. The fetched bytes are encoded into the generated output, so an attacker who supplies the document obtains arbitrary local file reads or server-side requests.
- N00088 (under M018) **Integrity-unprotected saved-request cookie drives post-login fetch**: After authentication, the server determines the post-login destination from a client-held cookie that stores the originally requested URL, but the cookie carries no integrity protection (it is neither signed nor encrypted). An attacker can forge the cookie to an arbitrary URL, and the server uses it both for the redirect and for a server-side HTTP GET, so requests originate from the server's network position.
- N00087 (under M010) **Format pattern omits semantic constraint on identifier component**: A validator for a structured identifier is implemented as a pattern that enforces the overall shape and per-field widths but not every rule that makes a value meaningful. A numeric component that can never take a certain value (for example an all-zero sequence) still matches the pattern, so the validator reports an impossible identifier as valid and callers treat that verdict as proof the identifier is real.
- N00086 (under M010) **Malformed identifier resolves to a default record**: A record lookup accepts a path value that is not a valid identifier (in the reported case, the literal route-placeholder token) and resolves it to an existing record, the one with the lowest database key, instead of returning not found. Callers thus reach real objects without knowing their identifiers. When the same resolution feeds a delete action, deleting the resolved record makes the next-lowest record resolvable, so repeated requests walk through and destroy the stored data.
- N00085 (under M015) **Origin-scoped credentials carried across a cross-origin redirect**: An HTTP client that follows redirects builds the redirected request by copying the original request and replacing only the URL, so credentials scoped to the original origin (an Authorization header, authentication mode/username/password, cookies) stay attached. When the redirect target differs in scheme, host or port, those credentials are sent to an origin they were never intended for.
- N00084 (under N00044) **Markup renderer emits embedded raw HTML unsanitized**: A lightweight-markup renderer converts attacker-authored content to HTML while allowing raw inline HTML, and the result is inserted into a page without sanitization. Script markup embedded in a document or comment then executes in the application origin for every viewer, making it stored XSS that can act with a privileged viewer's rights.
- N00083 (under M016) **Symlink entry redirects a later same-path file write**: An archive extractor processes entries asynchronously, and a check that rejects writes through symlinks is evaluated per entry against the filesystem state at that moment. A first entry creates a symlink at a path, while a second entry with the same path is scheduled as a regular file; because the second entry's symlink check runs before the first entry's link is resolved, the file write follows the link to an attacker-chosen target outside the output directory.
- N00082 (under M019) **Write endpoint accepts executable file type into a served directory**: A server exposes an HTTP write method (PUT) that stores request bodies on disk, and the storage location lies inside a directory the same server serves and interprets. Because the uploaded file's type or extension is not restricted, an attacker uploads a server-executable script and then requests it, so the server compiles and runs the attacker's code.
- N00081 **Security option dropped when translating to internal policy**: A public verification API accepts documented security constraints, but the translation step that builds the internal policy object copies only a subset of them. An option such as required certificate extension OIDs is therefore silently discarded and never reaches the verifier, so inputs the caller intended to reject are accepted with no error or warning.
- N00080 **Privileged lookup inside attacker-controlled root loads code**: A privileged process changes its filesystem root to a directory the attacker can write, then performs a user, group or library lookup before dropping privileges. The lookup consults configuration inside the new root and loads shared modules from paths resolved there, so attacker-planted libraries execute with the process's retained privileges.
- N00079 (under M011) **Cyclic reference chain resolved without a visited set**: A resolver expands references (symbolic refs, aliases, redirects, includes, links) recursively, enforcing a depth limit only when the caller supplies one and tracking no set of already-visited targets. An untrusted source supplies a cycle (a points to b, b points to a), so resolution never terminates. When the references are persisted, every later operation that resolves them hangs, making the denial of service persistent.
- N00078 (under M016) **Deny-listed field bypassed through auto-generated subfield**: A field-level access policy hides fields by matching exclusion rules against field names, but the data layer also exposes auto-generated subfields of those fields whose names differ while returning the same values. A query, aggregation or sort that references the derived name never matches the exclusion rule, so a caller who is authorized for the index but not for the field receives the restricted values.
- N00077 **Predictable credential from a non-cryptographic PRNG**: A credential for a newly provisioned account is generated with a PRNG that is unsuitable for cryptographic use, or is seeded from low-entropy and predictable values, so the secret has far less entropy than its length suggests. An attacker who can estimate the seed or enumerate the small output space predicts the password and authenticates as the provisioned account.
