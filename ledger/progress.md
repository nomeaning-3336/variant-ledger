# Ledger build progress

Updated 2026-12-12 12:25 UTC, round 81, phase B (Snap settles its confident matches).

- Advisories done: 15,523 of 33,448 (46.4%), 848 per hour this run, about 21 hours to go
- Registry: 24 starting entries + 3,406 new
- Outcomes: 10,852 decided by Savant, 781 settled by Snap, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 484 too vague, 3 failed (retried on the next start)
- Last 600 advisories Savant decided: 30% needed a new entry; Savant agreed with 94% of the last 100 confident Snap matches it also decided
- Savant tokens: 1,887.5M in, 42.8M out ($210.16 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (505): Request parameter reflected into HTML without context-aware encoding
- N00001 (479): Unnormalized user-controlled path component reaches a filesystem operation
- M019 (416): Attacker data reaches an interpreter
- M017 (317): Object reference not checked against the caller (IDOR)
- N00223 (262): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00050 (216): State-changing action authorized only by ambient session credential
- N00062 (203): Privileged endpoint omits caller permission check
- M018 (144): Server fetches an attacker-influenced URL (SSRF)
- N00018 (139): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00309 (124): Dangling delegation to an unclaimed third-party namespace
- N00154 (120): Raw sensitive value copied into a secondary output
- N01471 (118): Persisted form fields rendered as live HTML
- N00205 (110): Open redirect through an unvalidated destination parameter
- N00227 (107): Untrusted URL emitted as link target without scheme restriction
- N00335 (101): Stored author content rendered unescaped in an administrative listing
- N00034 (100): Special key in dynamic assignment reaches prototype accessor
- N00206 (96): External entity resolved from untrusted XML
- N00074 (95): Persisted configuration label rendered as live HTML
- N00215 (90): Framing character in attacker value splits an output record
- N00363 (85): Request parameter interpolated into executable script context

## Newest entries

- N03406 (under N00075) **Token validity window not enforced by verifier**: A token or cookie carries a lifetime or issue time that the verifier never compares with the current time. The signature and identity checks pass, so a captured token keeps authenticating after its declared lifetime has ended.
- N03405 (under M016) **Ignore rules scoped to one workspace level**: A packaging tool operating on a multi-package tree evaluates exclusion files only from the package directory it is building, so exclusion files at the root of the tree are never consulted. Files that the root rules were meant to keep out of the artifact are therefore included in published output.
- N03404 (under N01438) **Peer message references unallocated multiplexed channel ID**: A multiplexed protocol client dispatches peer-sent channel-scoped messages to application callbacks without checking that the channel identifier was allocated by this side and is established. A peer that predicts the sequential identifiers can inject lifecycle events for channels the application never opened or has already released.
- N03403 (under N02405) **Nested deserializer call missing from scanner denylist**: A static scanner judges serialized data safe by checking the callables it references against a denylist of known-dangerous names. A permitted library callable can itself invoke a deserializer on a byte string carried in the payload, so the real loader decodes a second object graph that the scanner never inspected.
- N03402 (under M016) **Privileged copy preserves source-supplied setuid bit**: A privileged process copies or syncs files from a source it does not fully trust and applies the source's permission metadata, including the set-user-ID bit, to the destination. Because the copy runs with elevated rights, a setuid bit that the less-privileged source controls is carried into a location that later executes with the owner's authority.
- N03401 **Verifier omits a field of a validated composite object**: A verifier compares a received composite object (for example a state or validator set fetched from several peers) against a trusted reference, but its comparison skips one or more fields that drive later decisions. A copy that differs only in an unchecked field passes verification and is adopted as authoritative, so the node later makes decisions from data no honest peer agreed on.
- N03400 (under N00056) **Allow-listed template helper returns arbitrary server configuration key**: A template sandbox permits a helper that looks up server configuration by a name the template supplies, and the helper returns any key without filtering. Secrets held in configuration, such as credentials and private keys, are then readable from attacker-authored templates and are copied into the rendered document delivered to other users.
- N03399 (under N02040) **Fetched artifact executed on load without integrity check or confirmation**: A component downloads a code-bearing artifact (template, plugin or module) from a remote source, stores it locally, and executes its module-level code during ordinary loading. No digest, signature, pinned origin or explicit user confirmation is checked between fetch and first execution, so whatever the source serves at fetch time is what runs.
- N03398 (under M019) **Request-selected trust flag loads remote code from attacker-named artifact**: An endpoint accepts a reference to a remote artifact whose content includes executable module code, together with a flag in the same request that consents to running that code. When the flag is set, the loader fetches the artifact and executes its code inside the service process, so the consent gate that should protect the loader is set by the requester.
- N03397 (under N00461) **Pending second-factor session outlives its attempt window**: A pending second-factor verification state is kept in a session or token whose validity period is longer than the window used to count and limit failed attempts. The attacker can spread guesses across successive attempt windows while reusing the same pending state, so the per-window limit never accumulates into a lockout.
- N03396 (under M021) **Recipient resolved by partial identifier match**: A system maps an identifier taken from data it did not verify (such as an author address in change metadata) to an internal principal by matching only a component of it, such as the local part before the domain. Because that component is not unique across domains, the match can select a different principal, or an address with no account, and sensitive content is delivered to that party.
- N03395 **Caller-declared work buffer size not checked against algorithm requirement**: A native routine takes a caller-supplied buffer or block-count parameter that determines how much working memory it writes. The routine does not verify that the declared size meets the minimum its algorithm requires, so an undersized buffer is written past its end.
- N03394 (under N00414) **Declared body length not reconciled with received data**: A receiver reads a body length from a header or control field but does not count the body bytes actually received against that declaration. Excess data past the declared length, or a stream closed before it, is accepted, and downstream consumers that trust the declared length see a different body than was delivered.
- N03393 (under M019) **Name-resolved callable outside declared set**: A dispatcher resolves an attacker-supplied name against the declared set and registry, then falls back to a broader ambient namespace such as module globals or the main module, and invokes whatever callable it finds. Callables never declared for this caller become reachable simply by name.
- N03392 (under N00082) **Case-variant extension bypasses case-sensitive denylist**: An override filename path validates its extension case-preservingly against a denylist written in lowercase, while the default path lowercases first. A mixed-case variant of a denied extension passes validation and is stored with that extension, and a case-insensitive resolver then executes or serves it as the denied type.
