# Ledger build progress

Updated 2026-12-08 16:49 UTC, round 14, phase A (Savant decides every advisory).

- Advisories done: 870 of 33,404 (2.6%), 298 per hour this run, about 109 hours to go
- Registry: 24 starting entries + 333 new
- Outcomes: 537 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 32 too vague, 0 failed (retried on the next start)
- Last 550 advisories Savant decided: 53% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=141)
- Savant tokens: 9.4M in, 1.8M out ($1.86 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (54): Attacker data reaches an interpreter
- N00001 (43): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (28): Object reference not checked against the caller (IDOR)
- N00044 (25): Request parameter reflected into HTML without context-aware encoding
- N00074 (22): Persisted configuration label rendered as live HTML
- N00018 (16): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (14): Server fetches an attacker-influenced URL (SSRF)
- M011 (11): Charged cost doesn't bound actual work
- N00050 (11): State-changing action authorized only by ambient session credential
- N00062 (11): Privileged endpoint omits caller permission check
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- M004 (8): Unbounded arithmetic reaches a special value
- N00034 (8): Special key in dynamic assignment reaches prototype accessor
- N00056 (8): Template sandbox does not isolate the host runtime
- N00223 (8): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00206 (7): External entity resolved from untrusted XML
- M003 (6): Invariant enforced only by the honest client
- M021 (6): Identifier validated by prefix or substring

## Newest entries

- N00333 (under N00190) **Legacy CBC padding oracle from length-byte-only padding check**: A protocol endpoint still negotiates a legacy version that uses CBC with MAC-then-encrypt and validates padding only through its final length byte, so an unacceptable padding and an acceptable padding with a bad MAC produce observably different responses. An attacker who can inject or reorder ciphertext records replaces the final block with an earlier block, making the last plaintext byte a function of a target byte, and iterates guesses of the padding-length byte to recover the target one byte per block.
- N00332 (under N00227) **User-controlled display name linkified in outbound email**: A profile field the user can edit, such as a first name, is interpolated into invitation or notification emails and rendered as a hyperlink. An attacker can therefore make mail sent from the application's trusted address carry links to arbitrary sites, exposing recipients to phishing and degrading the sender's reputation.
- N00331 (under M024) **Destructive window API lacks creator check**: An operation that destroys a browsing context (closing a window) is exposed to web content without verifying that the caller is the script that opened that window. Engines that enforce the script-closable ownership rule ignore the call for user-opened windows, so the missing check lets ordinary content terminate the top-level window it runs in.
- N00330 **Executable shipped without address space layout randomization**: An executable is compiled and linked without address space layout randomization (no dynamic base or position-independent code), so its image maps at the same addresses in every process. A memory-corruption primitive in that process can then reuse existing code at known addresses, turning an unreliable corruption into a dependable code-reuse exploit.
- N00329 (under M007) **Unicode host display diverges from punycode navigation after authority-delimiter parsing**: A URL field is validated or displayed in its Unicode internationalized-domain form, while the navigation path canonicalizes the host to its ASCII-compatible (punycode) form. An authority delimiter such as `@` makes the validator and the URL parser disagree about which substring is the host, so a lookalike internationalized host passes validation and the user is later sent to the punycode form of that lookalike host.
- N00328 (under N00044) **DOM-configured widget fetches attacker URL and injects response as HTML**: A client-side widget reads a resource URL from attributes of a DOM element and loads it, inserting the response into the document as HTML. An attacker who can inject attributes into that element (for example through an attribute-context escaping gap in a reflected parameter) controls the URL and therefore the markup and script that execute. Because the script arrives in a separate response, it is absent from the request and evades server-side filters and client-side XSS auditors.
- N00327 (under N00207) **Removed participant keeps real-time media session**: Removing a participant from a conversation updates the participant list but does not terminate the participant's active call session. The media server still treats the removed participant as a call member and establishes peer connections to participants who join later, so the removed participant receives their audio and video while the other participants' UI shows no such participant.
- N00326 **Duplicate metadata key multiplies an accumulated total**: A wallet or indexer derives the outputs that belong to it by scanning an attacker-controlled metadata field for a key, and adds each matching output's amount to a running total once per occurrence of that key. Because the sender can repeat the field, the same outputs are counted once per duplicate and the reported received amount becomes the true amount multiplied by the number of copies, while the authoritative balance remains correct. Tracking which keys were already processed, or rejecting duplicate keys, prevents the inflation.
- N00325 (under N00223) **Legacy protocol handshake ignores disabled cipher configuration**: An operator disables an obsolete protocol version by removing its ciphers from the configured cipher list, which is the documented procedure. The handshake implementation for that protocol version performs its own cipher selection and never consults the configured list, so it still negotiates ciphers the operator believes are disabled. The endpoint therefore remains exposed to attacks the configuration was meant to prevent, including cross-protocol attacks that use the legacy handshake as an oracle for a session established under the modern protocol.
- N00324 **Stream handle freed before its last use**: A file-metadata parser opens a stream for an attacker-supplied file and keeps a pointer to the stream object. On a crafted input, a cleanup or error path frees the stream, and a later operation in the same parse dereferences that pointer, so memory returned to the allocator is read or written as if it still held the stream.
- N00323 **Existence oracle from conditional link rewriting**: A renderer resolves a user-supplied link that names a resource inside a parent container and rewrites it to a relative or canonical internal URL only when the named resource exists, without consulting whether the author or viewer may know about that resource. The rendered link target is observable, so an attacker who can guess names distinguishes an existing private resource from a nonexistent one even though the resource itself remains inaccessible.
- N00322 (under N00044) **Auto-linked URL text interpolated into HTML without context escaping**: A markup renderer auto-detects a URL-like substring in attacker-authored text and emits an anchor built from that match, copying the raw text into HTML attribute values and link text without escaping HTML metacharacters for those contexts. Because URL-like text can contain quotes, angle brackets and tag-like sequences, the browser parses part of the attacker text as new attributes or elements, including event handlers.
- N00321 (under M011) **Request-supplied output dimensions drive unbounded generation work**: An endpoint generates an artifact whose size and cost are determined directly by numeric dimensions taken from the request. No maximum is enforced before allocation, rendering and serialization, so a tiny request produces work and a response payload proportional to the product of the supplied values, consuming CPU, memory and bandwidth. The request can be repeated cheaply, so a few clients can saturate the service.
- N00320 (under N00154) **Credential embedded in publicly served documentation**: A credential for a system is written into training or reference material, and that material is published on a public web server without authentication. Search engines index it, so anyone can download it, and because the credential is often never rotated it can still authenticate to the described system and expose whatever data that system holds.
- N00319 (under N00154) **Overlay-only redaction leaves the underlying value intact**: A sensitive value inside a published file is hidden by drawing an annotation, shape or layer over it rather than by removing or obscuring the underlying content. The original bytes stay in the distributed artifact, so anyone who downloads it recovers the value by moving or deleting the overlay, or by extracting the embedded object instead of viewing the rendered page.
