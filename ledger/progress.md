# Ledger build progress

Updated 2026-12-11 17:48 UTC, round 70, phase B (Snap settles its confident matches).

- Advisories done: 12,733 of 33,448 (38.1%), 183 per hour this run, about 113 hours to go
- Registry: 24 starting entries + 2,857 new
- Outcomes: 9,248 decided by Savant, 678 settled by Snap, 1,533 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 368 too vague, 37 failed (retried on the next start)
- Last 600 advisories Savant decided: 28% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=5)
- Savant tokens: 1,369.4M in, 35.5M out ($154.69 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (450): Request parameter reflected into HTML without context-aware encoding
- N00001 (390): Unnormalized user-controlled path component reaches a filesystem operation
- M019 (355): Attacker data reaches an interpreter
- M017 (290): Object reference not checked against the caller (IDOR)
- N00223 (198): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00050 (189): State-changing action authorized only by ambient session credential
- N00062 (165): Privileged endpoint omits caller permission check
- M018 (126): Server fetches an attacker-influenced URL (SSRF)
- N00309 (123): Dangling delegation to an unclaimed third-party namespace
- N00018 (106): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00205 (99): Open redirect through an unvalidated destination parameter
- N00227 (92): Untrusted URL emitted as link target without scheme restriction
- N00335 (90): Stored author content rendered unescaped in an administrative listing
- N01471 (89): Persisted form fields rendered as live HTML
- N00154 (88): Raw sensitive value copied into a secondary output
- N00034 (85): Special key in dynamic assignment reaches prototype accessor
- N00206 (84): External entity resolved from untrusted XML
- N00074 (81): Persisted configuration label rendered as live HTML
- N00363 (79): Request parameter interpolated into executable script context
- N00215 (78): Framing character in attacker value splits an output record

## Newest entries

- N02857 (under N01355) **Inverted polarity when mapping a positive security option onto a negative internal flag**: A user-facing security option is positive (enable certificate verification) while the internal transport setting it controls is negative (skip/insecure verification). The translation assigns the enabling value directly to the skipping field without negating it, so the option that requests protection turns it off and the default leaves it on. The inverted mapping is codified as expected behavior, so the operator who explicitly enables verification silently runs without peer authentication and is exposed to man-in-the-middle attacks on the backend connection.
- N02856 (under N00223) **Field-level redaction bypassed by deletion revision in change history**: A change-history or diff view suppresses sensitive values by recognizing the field that holds them in the live object's structure. When that object is deleted, the deletion is rendered as a generic diff of serialized state in which the field is no longer recognized, so the secret (for example a password hash) is emitted in cleartext among ordinary removed lines. The value survives in history after the object is gone, so the redaction must be keyed to the origin of the data rather than to the object's current structure.
- N02855 (under M016) **First-created alias selected for templated policy**: An identity can have several aliases that point at the same entity for one authentication mount. A templated access-control policy resolves alias metadata by taking the first-created matching alias instead of the alias that authenticated the current request, so the policy is evaluated against a different identity alias than the one in use.
- N02854 (under M005) **Unauthenticated metadata region merged over signed region**: A signed container carries metadata in two regions: one covered by the signature and one outside it. The parser appends both regions to a single field collection without recording which region each value came from, and because the unprotected region is processed after the protected one, its values silently replace the authenticated values that consumers later read.
- N02853 (under N01355) **Peer-supplied CA adopted as trust anchor**: A client configured to skip certificate verification still fetches CA certificates from the peer it is connecting to (for example from a server-stored setting) and adopts them as trust material. Because the fetch happens before the peer is authenticated, an on-path attacker who terminates the handshake answers with a CA it controls, so the client trusts the attacker as the server while the credential headers it sends remain readable and modifiable.
- N02852 **Keyed-authenticator name on an unkeyed digest**: A cryptographic helper is exposed under a class or function name that implies keyed message authentication, but the function takes no key and returns an ordinary unkeyed digest. A caller who trusts the name uses the output as a MAC, yet anyone can recompute that value, so the result proves nothing about who produced the message.
- N02851 (under N02213) **Self-consistent digest list accepted as per-item signature verification**: A verifier checks the signature of the enclosing bundle and then authenticates each item by recomputing a digest from the item's own fields and comparing it with a digest list that the same bundle signer signed. Because one key produced both the item and the expected value, the comparison proves only that the bundle is internally consistent, not that each item's purported author signed it; items whose author signatures are missing, invalid or forged verify successfully, so all trust collapses to the bundle signing key.
- N02850 (under N00275) **Sanitizer recursion misses filter-carrying wrapper operators**: A security sanitizer for untrusted structured query input neutralizes leaf values and recurses only into a fixed set of known combinator keys, treating every other operator key as opaque data. The query engine also accepts other operators, including undocumented internal ones, whose arguments are themselves full sub-filters, so selectors nested inside those wrappers are never inspected and execute unchanged. The filter's verdict is then treated as authorization to send the whole structure to the database.
- N02849 (under M002) **Reserved selector property resolves an attacker string to a component or element**: A server-side component endpoint accepts an arbitrary property bag for a component and forwards properties the component does not declare as attributes onto its single root element. When the root is polymorphic and treats a reserved attribute name as a selector directive, a plain string value is resolved by the dynamic-component machinery to a globally registered component or to a native element, and the requester also controls the properties passed to the instantiated target.
- N02848 **Library configuration published into global scope**: A library assigns its configuration value to a variable in the global scope instead of keeping it internal, so the assignment can overwrite an existing global that other code relies on. Code that reads that global afterwards receives the library's value instead of its own, and the application misbehaves.
- N02847 (under N00018) **Untrusted serialized pattern reconstructed as live regular expression**: A deserializer turns pattern text carried in an untrusted payload into a live regular expression without bounding the pattern's length or its backtracking complexity. The reconstructed pattern can be arbitrarily large, exhausting runtime memory during deserialization, or can backtrack catastrophically when later matched against input, consuming CPU far beyond what the payload's size suggests.
- N02846 (under M021) **Substring-matched authentication exemption**: An authentication gate admits a request because its request target merely contains fixed fragments associated with an unrelated page (a keepalive for an authentication view), instead of validating a credential or a session bound to the endpoint. The admitted handler then parses caller-controlled structured messages with unchecked type assumptions and performs no local failure recovery, so incomplete or wrongly typed input terminates the serving process.
- N02845 (under N02012) **Unawaited asynchronous authorization predicate**: An authorization predicate is implemented as an asynchronous operation that eventually resolves to a boolean, but its call sites test the returned pending-result object directly, typically by negating it. The pending-result object is truthy regardless of the eventual boolean, so the denial branch is never taken and protected actions execute for unauthorized callers.
- N02844 (under N00001) **Confinement check missing in a configuration-selected sibling implementation**: A resource or filesystem abstraction has several implementations, and configuration (for example a relative versus an absolute location) selects which one backs a given operation. Only one implementation normalizes caller-supplied path components and confines them to the intended directory; the sibling implementation reaches the same filesystem operations without that validation, so switching the configuration exposes the unguarded path.
- N02843 (under M016) **Peer identity verified against the resolved address**: Endpoint identification for a TLS connection compares the peer certificate against the IP address that the requested host name resolved to, because the socket was created without an explicit hostname and the implementation falls back to the peer address. The value being verified is therefore produced by name resolution, so an attacker who can poison or spoof DNS makes the certificate match the address the connection was steered to, and the connection is accepted as the intended peer.
