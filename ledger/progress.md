# Ledger build progress

Updated 2026-12-13 15:04 UTC, round 122, phase B (Snap settles its confident matches). Imported 109 new entries from the batched Savant workers.

- Advisories done: 28,588 of 33,448 (85.5%), 0 per hour this run
- Registry: 24 starting entries + 4,821 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 10,458 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,013 too vague, 13 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1106): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (676): Request parameter reflected into HTML without context-aware encoding
- M019 (544): Attacker data reaches an interpreter
- N00223 (498): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (443): Object reference not checked against the caller (IDOR)
- N00062 (362): Privileged endpoint omits caller permission check
- N00018 (323): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (323): State-changing action authorized only by ambient session credential
- N00154 (315): Raw sensitive value copied into a secondary output
- N01471 (264): Persisted form fields rendered as live HTML
- N00206 (251): External entity resolved from untrusted XML
- N00205 (194): Open redirect through an unvalidated destination parameter
- N00203 (189): Malicious package published under a name consumers install
- M018 (186): Server fetches an attacker-influenced URL (SSRF)
- N00034 (181): Special key in dynamic assignment reaches prototype accessor
- N00010 (167): Code or resource fetched over an unauthenticated channel
- N00335 (152): Stored author content rendered unescaped in an administrative listing
- N00215 (140): Framing character in attacker value splits an output record
- N00227 (134): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N04821 **Return from loop in nested call emits invalid jump**: A code generator compiles a return statement inside a loop body without preserving the loop's cleanup and stack state across nested internal calls. The emitted jump targets an invalid instruction position or leaves the operand stack inconsistent, so execution reverts even though the source is valid.
- N04820 **Named character class contradicts specified membership**: A text utility defines named character classes with a boundary character assigned to the wrong class, so the class that should contain only visible characters also contains the space and the class that should contain printable characters excludes it. Scripts that rely on the documented class semantics then delete or retain the wrong characters, silently corrupting data.
- N04819 **Recreated object inherits state from deleted predecessor**: A state transition recreates an object whose previous instance was marked deleted. The recreation routine returns the deleted instance as the previous object, and the new object copies stored fields such as balance from it, so value that should have been discarded survives the deletion. Whether the stale value is later observed or the object disappears depends on the following operations, so independent nodes can compute different state.
- N04818 (under M004) **Signed multiply-divide rounding ignores divisor sign**: A signed multiply-divide routine chooses its rounding direction from the sign of the intermediate product alone, so when both that product and the divisor are negative it rounds the wrong way. The same routine down-converts a wider intermediate after checking only the upper bound, so a negative overflow wraps to a large positive value. Both errors produce a result that violates the exact rational value while the routine reports success.
- N04817 **Protocol-family disable flag not applied at interface creation**: An interface is created for a network that is configured as single-protocol, but the protocol family that was supposed to be disabled remains enabled by default. The interface therefore acquires link-local addresses, multicast memberships and advertisement processing, exposing traffic and services outside the configured network policy.
- N04816 (under M019) **Untrusted input concatenated into XPath expression**: A user-supplied value is concatenated directly into an XPath expression without escaping XPath metacharacters. The injected syntax changes the predicate or selects unintended nodes, so the query returns elements outside the intended filter.
- N04815 (under M015) **Tenant-unscoped lookup of a bearer verification token**: A one-time verification or bearer credential is looked up by its key alone in a store shared by several tenants, without the tenant discriminator that scopes where it was issued. A key issued in one tenant therefore resolves and authenticates in another tenant.
- N04814 (under N00227) **URL fragment assigned to navigation sink without scheme restriction**: Client-side code derives a URL from the location fragment and assigns it to a top-level navigation sink after only textual prefix stripping or decoding. A script-scheme value is therefore executed in the top window's origin instead of navigating to a safe destination.
- N04813 (under N02194) **Response-option override dropped by key-naming mismatch**: A component stores response-header overrides in an option map keyed with one naming convention while the code that emits the response reads the same options under a different convention (for example PascalCase keys versus lowercase-hyphenated names). The intended attachment disposition is therefore never applied, so an uploaded active document is returned inline and rendered in the application origin.
- N04812 (under M012) **In/out required length ignored when resizing buffer**: A wrapper calls an API whose count parameter is in/out: on a too-small buffer the callee reports the required count in that parameter and fails. The wrapper enlarges the buffer by a fixed factor but reuses the stale count variable on the next call, so the callee is told the buffer is larger than it is and writes past the allocation.
- N04811 (under N01372) **Arithmetic expansion executes unvalidated numeric-looking operand**: A shell script builds an arithmetic expression from an option value intended to be numeric, validating only a separate syntactic form. The shell's arithmetic evaluator expands array subscripts and other constructs inside the operand, so an attacker-supplied expression containing a command substitution executes commands.
- N04810 (under N00110) **Option guard validates names but not split value tokens**: A security guard reconstructs the option tokens a command builder will emit from the keys of an options map and checks only those tokens against a denylist. In a mode that splits single-character options, the builder emits the option's value as a separate argument, so a value beginning with a blocked long option is parsed by the downstream program as that option.
- N04809 (under M019) **Per-field sanitization before concatenation**: A sanitizer neutralizes dangerous operators in each template value separately, but the values are concatenated afterward, so operator fragments split across adjacent values recombine into a live operator in the final command string. The command interpreter then executes the reconstructed operation.
- N04808 (under M011) **Unbounded per-connection queue of deferred requests**: A per-connection queue retains a request-derived value for every inbound message, but it is drained only when the application later produces a response. A peer that pipelines requests faster than responses are produced makes the queue grow without any size limit, exhausting memory.
- N04807 (under M011) **Unbounded per-actor upload storage**: An upload feature accepts an unlimited number of files from one authenticated actor and stores each in shared persistent storage without a per-actor count or byte quota. Repeating ordinary uploads consumes disk and inode capacity until the service or host becomes unavailable to other users.
