# Ledger build progress

Updated 2026-12-13 18:20 UTC, round 133, phase B (Snap settles its confident matches). Imported 51 new entries from the batched Savant workers.

- Advisories done: 31,770 of 33,448 (95.0%), 0 per hour this run
- Registry: 24 starting entries + 5,000 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 13,502 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,151 too vague, 5 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1117): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (809): Request parameter reflected into HTML without context-aware encoding
- M019 (687): Attacker data reaches an interpreter
- N00223 (588): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (469): Object reference not checked against the caller (IDOR)
- N00062 (456): Privileged endpoint omits caller permission check
- N01471 (400): Persisted form fields rendered as live HTML
- N00050 (341): State-changing action authorized only by ambient session credential
- N00018 (324): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00154 (318): Raw sensitive value copied into a secondary output
- M018 (284): Server fetches an attacker-influenced URL (SSRF)
- N00206 (255): External entity resolved from untrusted XML
- N00335 (208): Stored author content rendered unescaped in an administrative listing
- N00203 (195): Malicious package published under a name consumers install
- N00205 (195): Open redirect through an unvalidated destination parameter
- N00034 (186): Special key in dynamic assignment reaches prototype accessor
- N00010 (173): Code or resource fetched over an unauthenticated channel
- N00215 (163): Framing character in attacker value splits an output record
- N00227 (160): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N05000 **Hostname-only verification exemption disables all certificate checks**: An option documented to relax only hostname matching is wired into the transport setup so that it turns off certificate chain and identity validation as a whole. A user who asks for the narrow exemption loses peer authentication entirely, and an on-path attacker presenting any certificate is accepted.
- N04999 **Policy update drops a condition but keeps the allow**: An automated configuration change removes a restricting element (a condition) from an access or trust policy while leaving the granting element (an allow statement) in place. The resulting policy is syntactically valid and still looks intentional, but it now grants the action to every principal the condition was meant to limit.
- N04998 (under M010) **Zero-valued internal node satisfies Merkle multiproof**: A Merkle multiproof verifier reconstructs the root from supplied leaves and proof nodes without rejecting a zero-valued node at a shallow depth. Because that node is treated as a valid subtree, an attacker can choose arbitrary leaves and still produce a multiproof that verifies against the root.
- N04997 (under M024) **Ineffective privilege drop leaves privileged context for later untrusted work**: A privileged helper is supposed to switch to an unprivileged identity before processing attacker-supplied configuration. On at least one path the drop does not take effect, so later operations run with the helper's original privileges. The attacker's configuration then selects destructive filesystem actions that only the retained privilege makes possible.
- N04996 (under N04194) **Forwarded datagram correlation reduced to an oracle-validated port**: A protocol translator forwards queries over a datagram transport while reusing a constant in-band transaction identifier, leaving the source port as the only unpredictable correlation field. A side channel tied to the quoted port, such as differing latency or an error response, tells an off-path attacker whether a guessed port is correct.
- N04995 (under N00077) **Credential-obfuscation key from a predictable seed**: A credential-bearing value is obfuscated with a key generated from a predictable seed rather than a per-deployment secret. When the obfuscated value appears in logs, anyone who can reconstruct the seed reverses the obfuscation and recovers the credential.
- N04994 (under N01716) **Adaptive password hash with insufficient work factor**: A password verifier uses an adaptive hash but configures its cost or iteration count below the policy minimum, so stored verifiers are much cheaper to test than intended. An attacker who reads the verifier store cracks passwords with far fewer computations per guess.
- N04993 **Collision-broken digest used as content identity**: Objects are addressed and deduplicated by a digest whose collision resistance is broken, and consumers treat that digest as proof that the bytes are the expected content. An attacker who can construct a collision makes two different objects share one identity, so malicious content is accepted under a trusted digest.
- N04992 (under N00077) **Password-reset key from public values and a small random range**: A password-reset credential is a fast hash over a known account identifier, an approximate request timestamp, a small random integer and a fixed salt. Anyone who knows the identifier and the request time can enumerate the small random space and test candidates against the recovery endpoint.
- N04991 **Replay path reuses secret execution parameters**: A replay or retry feature reconstructs an execution from the original request state, including credential-bearing parameters, and exposes that reconstructed state through an interface whose permission is meant only to allow re-running. The secret is therefore disclosed to a principal who could not read it from the original execution.
- N04990 (under N00105) **Live node property trusted over intrinsic type**: An in-place sanitizer decides whether to keep a live node from an attacker-overridable instance property (its exposed node name) instead of from the node's intrinsic type. A hostile live node from a less-trusted same-origin context can present an allowed name while actually being an active element such as script, so the active node survives sanitization and executes when inserted.
- N04989 (under M007) **Fragment-local escaping misses a terminator at the fragment boundary**: A serializer neutralizes a raw-text terminator inside each independently escaped fragment only when a following character in that same fragment ends the tag name. A fragment that ends exactly at the terminator is emitted unchanged, and the surrounding serialized output supplies the delimiter and closing character, so the terminator becomes active in the concatenated document. The escaper's unit of analysis (one fragment) is smaller than the consumer's (the whole output).
- N04988 (under M019) **Interpolation value reinterpreted as nested lookup key**: A message-interpolation engine treats a substituted value that matches its placeholder syntax as another lookup key instead of as literal text, and a suffix on that key selects the unescaped variant of the resolved message. Untrusted data therefore chooses which stored string is inserted, and the inserted value bypasses the escaping applied to ordinary interpolations.
- N04987 (under N00105) **Namespace-prefixed element name bypasses local-name blocklist**: A sanitizer decides which elements to strip by comparing the fully qualified tag name, including any namespace prefix, against a blocklist of local names. The consuming parser resolves the prefix to the blocked namespace and executes the element, so disallowed active content survives sanitization.
- N04986 (under M007) **Denylist matching on unnormalized tokens**: A security filter rejects dangerous constructs by matching literal token spellings in raw input, while the consuming parser first normalizes whitespace, control characters or character references. A token split by an unmodeled character or written with an alternate entity encoding is therefore invisible to the filter but reconstructed as the dangerous construct by the consumer.
