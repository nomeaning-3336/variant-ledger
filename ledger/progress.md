# Ledger build progress

Updated 2026-12-08 15:09 UTC, round 5, phase A (Savant decides every advisory).

- Advisories done: 250 of 26,295 (1.0%), 416 per hour this run, about 63 hours to go
- Registry: 24 starting entries + 151 new
- Outcomes: 243 decided by Savant, 0 settled by Snap, 0 decided by Claude Haiku, 7 too vague, 0 failed (retried on the next start)
- Last 250 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 83% of the time (n=54)
- Savant tokens: 1.8M in, 0.8M out ($0.58 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (18): Attacker data reaches an interpreter
- N00001 (16): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (7): Object reference not checked against the caller (IDOR)
- N00018 (6): Catastrophic backtracking in pattern matching on attacker-controlled input
- M024 (5): Privileged interface reachable by untrusted callers
- N00024 (4): Compromised publisher identity ships code under a trusted name
- N00044 (4): Request parameter reflected into HTML without context-aware encoding
- M007 (3): Parser differential
- M011 (3): Charged cost doesn't bound actual work
- M018 (3): Server fetches an attacker-influenced URL (SSRF)
- N00010 (3): Code or resource fetched over an unauthenticated channel
- N00062 (3): Privileged endpoint omits caller permission check
- N00077 (3): Predictable credential from a non-cryptographic PRNG
- N00009 (2): Client-controlled forwarding header trusted as peer identity
- N00013 (2): Name-based access policy bypassed through alias or indirection
- N00020 (2): Predictable shared temporary path pre-created by an attacker
- N00027 (2): Unbounded request body buffered before size validation
- N00034 (2): Special key in dynamic assignment reaches prototype accessor
- N00041 (2): Attacker-selected class or behavior instantiated from request configuration
- N00049 (2): Subscription event delivery bypasses per-object permission filters

## Newest entries

- N00151 (under M016) **Per-object authorization satisfied by permission on any object**: A per-object authorization check resolves the caller's required action against the collection of objects of that type instead of against the specific object being accessed. A caller who holds the action on any one object passes the check for every object of that type, so objects outside the caller's grant become reachable.
- N00150 **Installed package files shipped world-writable**: A published package artifact is packed with file modes that grant write access to group and other users (for example 0666 instead of 0644), and installation preserves those modes. Any local user or process on the host can then modify the installed code, and a later execution by the owning or a more privileged account runs the modified content.
- N00149 (under M011) **Copy length sizes allocation before source is clamped**: A memory-copy primitive grows its destination buffer from the requested offset plus length, both taken from attacker-controlled program input, before bounding the copy by the source bytes actually available. The declared length can vastly exceed the data being copied, so a small crafted program forces allocation proportional to the declared length rather than to the work performed. Cost accounting (gas) does not bound the allocation, so the process can be driven out of memory.
- N00148 (under M003) **Client-declared content digest trusted for shared blob storage**: An upload endpoint stores blob bytes under an identifier supplied by the client (a claimed content hash) without recomputing the hash from the received data, and the blob store is shared across repositories or tenants rather than scoped to the uploader. Any authenticated client can therefore write arbitrary content under another party's object identifier, and later fetches by that identifier return the attacker's content, poisoning artifacts consumers trust by hash.
- N00147 (under N00044) **Document data embedded in a script element without script-context escaping**: A viewer renders attacker-controlled content from a parsed document directly inside a script element, as script body or as a script value, without encoding for that context. HTML escaping does not neutralize script content, so the data can close the script element or inject script syntax and execute in the page origin.
- N00146 (under M024) **Wildcard cross-origin policy on an unauthenticated data endpoint**: A network service that returns sensitive data sends Access-Control-Allow-Origin: * on its responses, and its handler parses request bodies without checking the declared Content-Type. Browsers classify a text/plain POST as a CORS simple request, so any web page can send a valid RPC payload cross-origin without a preflight and then read the full response from script.
- N00145 (under M016) **Uploaded content served from the application origin without a content isolation policy**: An application stores files uploaded through a job parameter and serves them back from its own origin without a Content-Security-Policy or equivalent isolation that prevents the response from being treated as an active document. An attacker who can upload such a file stores markup or script that executes in the origin of any user who opens the served file, with that user's session. The isolation policy is applied to other served file locations but not to the parameter-upload serving path.
- N00144 (under N00020) **Privileged execution of staged binaries from a shared writable temp directory**: A privileged process stages executable binaries in a shared temporary directory obtained from the platform temp-path API and later loads them from there. The directory's permissions let unprivileged local users create files, and even when each run uses a randomized subdirectory name, a watcher can learn it through directory change notifications and replace the staged binary before it is loaded, so attacker code executes with the privileged process's rights.
- N00143 **Redaction bypass for punctuation-leading secret values**: A log-redaction routine decides whether a configuration value is sensitive from the value's leading character class or from a limited set of key prefixes. A password or security property whose value begins with punctuation is therefore emitted to the log in clear text instead of being masked.
- N00142 (under M019) **Stored serialized configuration deserialized without class restrictions**: Serialized data persisted in configuration fields is later passed to an object deserializer that allows arbitrary classes to be instantiated and does not verify integrity. An attacker able to write the configuration supplies a serialized object, and magic methods on the instantiated class chain through code already loaded in the application to execute attacker-chosen operations.
- N00141 **Length-delimited buffer consumed as NUL-terminated string**: An object stores binary data together with an explicit length field, and some constructors or setters legitimately produce data that is not NUL-terminated. Downstream functions ignore the length and apply C-string semantics (strlen, %s-style formatting, or scanning for a terminator), so the read continues past the end of the declared data into adjacent memory. The overrun surfaces as a crash (denial of service) or as disclosure of adjacent private memory such as keys or plaintext.
- N00140 (under M019) **Formula injection in exported tabular data**: An application writes attacker-influenced values into CSV (or similar tabular) output without neutralizing leading characters that a spreadsheet consumer interprets as a formula. When the exported file is opened, the spreadsheet evaluates those cells as formulas, so stored data becomes instructions executed in the spreadsheet's context, potentially running commands or exfiltrating other cells.
- N00139 **Bare executable name resolved from an attacker-writable directory**: A program launches a helper executable by a bare name instead of an absolute path, and the launch mechanism searches the program's own directory or the current directory before trusted system locations. An attacker who can place a file with that name in the searched directory gets their code executed by the program, often at the program's privilege level.
- N00138 (under M016) **Activation credential survives account disablement**: An activation endpoint authorizes the request only by matching a stored registration key, then sets the account to active without consulting the account's current disabled state. Disabling the account does not clear the key, so the original activation link remains a valid credential and undoes the administrative restriction.
- N00137 (under M007) **Empty attribute name bypasses HTML attribute escaping**: An HTML tag builder serializes a caller-supplied attribute map. When an attribute name is the empty string, the builder's escaping logic does not model the empty name as a distinct context, so the attribute value is emitted in malformed markup that a browser can reinterpret as a separate attribute name. A crafted value can therefore introduce an event-handler attribute and execute script.
