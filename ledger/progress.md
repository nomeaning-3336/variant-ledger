# Ledger build progress

Updated 2026-12-08 15:17 UTC, round 8, phase A (Savant decides every advisory). Stopped: STOP file found.

- Advisories done: 540 of 26,295 (2.1%), 1,306 per hour this run, about 20 hours to go
- Registry: 24 starting entries + 214 new
- Outcomes: 292 decided by Savant, 0 settled by Snap, 229 decided by Claude Haiku, 19 too vague, 0 failed (retried on the next start)
- Last 300 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=69)
- Savant tokens: 2.6M in, 1.0M out ($0.76 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (48): Attacker data reaches an interpreter
- N00001 (26): Unnormalized user-controlled path component reaches a filesystem operation
- N00074 (17): Persisted configuration label rendered as live HTML
- M017 (16): Object reference not checked against the caller (IDOR)
- M011 (11): Charged cost doesn't bound actual work
- N00018 (11): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (9): Server fetches an attacker-influenced URL (SSRF)
- M024 (8): Privileged interface reachable by untrusted callers
- N00044 (8): Request parameter reflected into HTML without context-aware encoding
- M007 (7): Parser differential
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00050 (6): State-changing action authorized only by ambient session credential
- N00056 (6): Template sandbox does not isolate the host runtime
- N00062 (6): Privileged endpoint omits caller permission check
- N00079 (6): Cyclic reference chain resolved without a visited set
- N00203 (6): Malicious package published under a name consumers install
- N00206 (6): External entity resolved from untrusted XML
- N00033 (5): Uninitialized pointer dereference on malformed record
- N00083 (5): Symlink entry redirects a later same-path file write
- N00091 (5): Eager allocation from peer-declared length prefix

## Newest entries

- N00214 (under M019) **Argument list flattened into one command-line string**: A process launcher joins its target and argument list into one command-line string that the operating system splits again into arguments. A double quote in the target or in an argument closes the quoting the launcher added, so the text after it becomes a separate argument, and the caller can insert arguments the launcher did not intend.
- N00213 (under M019) **Privileged service executes commands from a user-writable configuration file**: A service that runs with elevated privileges reads a configuration file whose contents name commands it executes. The file, or a directory on its path, can be written by a less-privileged local account, so that account controls the commands the privileged service runs when it next starts.
- N00212 (under M016) **Element type taken from a declared attribute instead of the buffer**: An operation chooses how to read its typed input buffers from a declared element-type attribute, and does not verify that each buffer's actual element type matches it. A buffer whose actual type differs is read as the declared type, which trips an internal consistency check and aborts the process.
- N00211 (under M007) **Attribute value that the browser parses again as a document**: A sanitizer keeps an attribute whose value is itself an HTML document and encodes that value as text, which is correct for the sanitizer's own parse. The browser decodes the character references and parses the decoded value again as a document, so markup the sanitizer treated as inert becomes live script. The two parses disagree about what the attribute contains, and the nested document is never checked.
- N00210 (under N00074) **Uploaded active-content file served inline from the application origin**: A user-uploaded file in a format that can carry script is protected on one route, such as a forced download or a restrictive policy, but another route serves the same upload, or a derived rendition of it, inline with an active type from the application origin. A victim who opens a crafted link to that route runs the script with the application's origin and access.
- N00209 (under M016) **Sanitizer context taken from a static classification of the sink**: A framework chooses the security context for a data binding from a static classification, such as the declaration that owns the binding or a table of attributes, instead of from the element and attribute that actually receive the value. When that classification is wrong or missing for the element, namespace or attribute involved, a URL-valued attribute is written without URL sanitization, so a script URL reaches the page.
- N00208 (under M011) **Unbounded nesting depth in a recursive parser**: A recursive parser or serializer for nested data has no depth limit, so a short input nested thousands of levels deep grows the call stack until it overflows. The resulting error ends the process when nothing catches it.
- N00207 **Disabled account keeps access through an existing token**: Token verification checks the token's signature and expiry but not the current state of the account it names. A token issued before the account was suspended keeps working until it expires, so suspension does not end access that was already granted.
- N00206 (under M019) **External entity resolved from untrusted XML**: An XML parser that honors document type declarations resolves external entity references when it parses or validates a document. The entity can point at a local file or a network address, so an attacker-supplied document makes the server read files or open connections the attacker chooses. The result can be disclosed in the parsed output, or the parsing can cause a denial of service.
- N00205 **Open redirect through an unvalidated destination parameter**: An endpoint takes a destination URL from a request parameter and redirects the browser to it without restricting the destination to the application's own URLs. A crafted link therefore sends the victim to an external site after the request completes.
- N00204 **Sensitive values printed to logs at a default verbosity**: A change to log levels or output routing makes values that are meant to stay hidden print at a level that is on by default. Anyone who can read that output, such as a CI log or a terminal, then sees the values.
- N00203 (under N00024) **Malicious package published under a name consumers install**: A package is published with malicious code in every version, so anyone who installs or runs it by name executes the attacker's code with their privileges. The code collects secrets and wallet data, and it can send system information to a remote host or download and run further code. The publisher is the attacker from the first release, so no account takeover is needed.
- N00202 **Diagnostic serializer deadlocks on lock held by normal work**: A newly added serialization method for shared per-peer state deadlocks when a diagnostic path calls it, such as verbose structured logging or a state-dump request. The deadlocked state blocks the threads that use it until the connection times out.
- N00201 (under M011) **Unseeded hash lets attacker-chosen keys collide**: A hash-keyed container uses a public, deterministic hash that is not seeded per process, and keeps keys with equal hash in one linear bucket. An attacker who controls key names can precompute many keys with the same hash, so each insert and lookup scans the bucket and building the container takes quadratic time.
- N00200 **Interrupt point inside a bulk operation exposes partial state**: A bulk operation such as a copy, fill, table growth or array copy contains preemption or fuel checks in the middle of its loop. Partly initialized elements, and raw addresses computed before the check, become visible to host callbacks or to later code if the operation is cancelled, so a store mutated at that point makes the resumed operation use stale addresses.
