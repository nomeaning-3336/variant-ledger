# Ledger build progress

Updated 2026-12-13 16:44 UTC, round 128, phase B (Snap settles its confident matches). Imported 42 new entries from the batched Savant workers.

- Advisories done: 30,520 of 33,448 (91.2%), 0 per hour this run
- Registry: 24 starting entries + 4,911 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 12,303 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,100 too vague, 8 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1113): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (774): Request parameter reflected into HTML without context-aware encoding
- M019 (630): Attacker data reaches an interpreter
- N00223 (564): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (463): Object reference not checked against the caller (IDOR)
- N00062 (436): Privileged endpoint omits caller permission check
- N01471 (366): Persisted form fields rendered as live HTML
- N00018 (323): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (323): State-changing action authorized only by ambient session credential
- N00154 (317): Raw sensitive value copied into a secondary output
- N00206 (252): External entity resolved from untrusted XML
- M018 (239): Server fetches an attacker-influenced URL (SSRF)
- N00335 (196): Stored author content rendered unescaped in an administrative listing
- N00205 (195): Open redirect through an unvalidated destination parameter
- N00203 (192): Malicious package published under a name consumers install
- N00034 (185): Special key in dynamic assignment reaches prototype accessor
- N00010 (168): Code or resource fetched over an unauthenticated channel
- N00215 (153): Framing character in attacker value splits an output record
- N00227 (151): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N04911 **Safety-halt signal downgraded by transaction panic recovery**: A module raises a panic to signal a safety-critical condition that should halt the chain, but it does so while executing an ordinary transaction, and the runtime's catch-all recovery around transaction execution converts the panic into a normal failed-transaction result code. The node keeps producing blocks, so the safety-over-liveness action never takes effect; the same condition evaluated outside transaction execution does abort the node.
- N04910 (under M010) **Convenience validity check replaces the subgroup check**: A signature-verification API accepts a caller-supplied option that asks it to reject the identity element. When that option is enabled, the implementation treats the convenience check as covering validity and omits the subgroup check required for untrusted points. A point outside the expected group is therefore accepted and can yield an alternative signature for a chosen message.
- N04909 (under N03510) **Variance declaration validated too weakly for trait-object lifetimes**: A safe abstraction ties a borrowed dependent value to the owner it borrows from and relies on the dependent type's declared variance to keep that borrow sound. Its compile-time validation of the declaration does not detect invariance introduced by trait-object lifetimes, so an invariant type is accepted as covariant and safe code can move or drop the owner while the dependent borrow is still live, producing use-after-free.
- N04908 (under M019) **Alias-key lookup miss falls through to eval-based conversion**: A result-processing layer resolves each stored field by its logical name in a registry keyed by logical names, while the backing store returns documents keyed by a configured storage alias. When the alias differs from the logical name the lookup misses, and the value is handed to a generic conversion helper that evaluates it as source code, so attacker-controlled stored content executes.
- N04907 **Per-request route parameters retained in shared router state**: A router captures named path parameters into storage that belongs to the router instance and does not clear it before matching the next request. A later request whose route leaves a named parameter unset is served with the value captured for an earlier request, so handlers act on stale, caller-influenced identifiers.
- N04906 (under M024) **Global resource namespace reachable without per-caller link authorization**: An application container exposes a global naming or directory namespace to deployed applications without limiting each application to the resources explicitly linked to it. Any application running in the container can therefore look up and use resources that were meant for other applications or for the container itself.
- N04905 **Ordered filter accept rule bypasses address-spoofing checks**: An ordered packet-filter ruleset admits link-layer discovery and neighbor-advertisement traffic with a broad accept rule placed before rules that enforce source MAC and source IP restrictions. Because rule evaluation stops at the accept, spoofed frames carrying another endpoint's addresses are forwarded without ever reaching the anti-spoofing checks.
- N04904 (under M024) **Authorization hook defaults to permit**: A model- or resource-level authorization predicate is overridable and its base implementation permits the operation, so any entry point that delegates to it instead of enforcing its own check admits the caller by default. Protection exists only where deployment code or configuration replaces the hook.
- N04903 (under M009) **Trust marker not cleared by an unrecognized mutating method**: A value is tagged as safe after sanitization, and the tag is expected to be removed whenever the value is mutated. A newly added in-place mutation method is not recognized by the safety-tracking layer, so the value keeps its safe tag while its contents change. A later consumer treats the mutated value as still sanitized and emits untrusted content into an HTML context.
- N04902 (under M019) **Include dispatcher trusts caller-selected resource and content type**: A server-side include or dispatch API accepts a caller-chosen resource path and lets the caller influence the content type under which that resource is emitted. The included resource is returned in the application's origin, so an attacker who can place content at a reachable path and select an HTML content type executes script in the victim's session.
- N04901 (under M016) **Ownership-reference field drives privileged deletion**: A restricted principal may modify its own object, but the admission check does not restrict a cross-object ownership field. Setting that field to reference a privileged resource the principal does not own makes a later garbage-collection pass delete the principal's object when the referenced resource is absent or removed.
- N04900 **Prototype-chain property resolution yields wrong internal type**: A property lookup walks a prototype chain controlled by untrusted script, and an inherited accessor returns a value whose internal representation does not match the type the consuming native operation expects. The operation then applies type-specific handling to that value, confusing object types and potentially redirecting execution.
- N04899 (under M007) **URL scheme delimiter mismatch between validator and consumer**: A URL validator locates the protocol by splitting on '://', while a browser or other URL consumer recognizes ':' as the scheme delimiter. A crafted URL can therefore present an allowed protocol and domain to the validator while the consumer resolves a different scheme or host, bypassing protocol and domain checks.
- N04898 (under N00026) **In-place sanitizer returns a force-removed raw-text root with unneutralized text**: A sanitizer running in an in-place mode detaches a disallowed raw-text element but hands the same node back to the caller. Its post-removal neutralization pass strips attributes only, so the element's text content, including an end tag for that element followed by attacker markup, survives verbatim. Serializing the returned node and re-parsing it in ordinary HTML context closes the raw-text element early and materializes the embedded markup as live elements with event handlers.
- N04897 (under M004) **Scaled array index wraps into a preceding storage slot**: A storage allocator places an element at a base plus a caller-supplied index scaled by the element size, computed in fixed-width arithmetic with no overflow guard. An index near the maximum of the index type makes the scaled offset wrap around, so the write addresses a storage slot that belongs to an earlier variable instead of the array.
