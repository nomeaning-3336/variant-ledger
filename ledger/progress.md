# Ledger build progress

Updated 2026-12-12 11:09 UTC, round 79, phase B (Snap settles its confident matches).

- Advisories done: 14,816 of 33,448 (44.3%), 3,171 per hour this run, about 6 hours to go
- Registry: 24 starting entries + 3,323 new
- Outcomes: 10,670 decided by Savant, 772 settled by Snap, 2,022 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 446 too vague, 12 failed (retried on the next start)
- Last 600 advisories Savant decided: 32% needed a new entry; Savant agreed with 94% of the last 100 confident Snap matches it also decided
- Savant tokens: 1,824.0M in, 42.0M out ($203.40 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (488): Request parameter reflected into HTML without context-aware encoding
- N00001 (455): Unnormalized user-controlled path component reaches a filesystem operation
- M019 (389): Attacker data reaches an interpreter
- M017 (309): Object reference not checked against the caller (IDOR)
- N00223 (249): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00050 (208): State-changing action authorized only by ambient session credential
- N00062 (192): Privileged endpoint omits caller permission check
- M018 (137): Server fetches an attacker-influenced URL (SSRF)
- N00018 (132): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00309 (124): Dangling delegation to an unclaimed third-party namespace
- N01471 (112): Persisted form fields rendered as live HTML
- N00205 (106): Open redirect through an unvalidated destination parameter
- N00227 (103): Untrusted URL emitted as link target without scheme restriction
- N00154 (101): Raw sensitive value copied into a secondary output
- N00335 (99): Stored author content rendered unescaped in an administrative listing
- N00034 (96): Special key in dynamic assignment reaches prototype accessor
- N00074 (93): Persisted configuration label rendered as live HTML
- N00206 (90): External entity resolved from untrusted XML
- N00215 (86): Framing character in attacker value splits an output record
- N00363 (85): Request parameter interpolated into executable script context

## Newest entries

- N03323 (under N00044) **Escaper returns raw value when coercion fails**: An escaping routine first converts its input to text and then encodes it. When that conversion is refused for a structured or ambiguous type, the routine returns the original, unencoded value, so the caller emits markup supplied inside the structure.
- N03322 (under N00001) **Containment base taken from the caller's own parameters**: A write is checked against a base directory, but the base is itself a request parameter. The attacker sets both the target and the base, so the containment check always passes and attacker-chosen bytes are written to any path the process can write.
- N03321 **Untrusted project tool runs without file-access confinement**: A tool that the host launches on behalf of untrusted content (for example a build pipeline named by a project's configuration) runs with the host's full file access instead of under a read/write policy limited to the content directory. Code executed through the tool can read or write files outside the project root.
- N03320 (under M016) **Fail-open validation on unmodeled command shape**: A validator inspects a command only when it parses into a shape it models, such as a simple argv. For complex shapes (pipelines, compound or nested forms) its fallback skips content validation instead of rejecting or analyzing the command, so the payload executes unchecked.
- N03319 (under M011) **Backtracking re-parse of nested structure on rewind**: A parser that speculatively parses an entry, fails to match the expected form, and rewinds to re-parse the same span under another production repeats that nested work at each nesting level. Total work grows exponentially with nesting depth while the input grows only linearly.
- N03318 (under N00293) **Attempt counter held only in process memory**: Failed-attempt counters that drive lockout or throttling are stored only in the memory of a running process. Any restart, crash or worker recycle clears them, so an attacker who can force the process to restart, through a separate crash bug or a dependable denial of service, resets the protection and regains the full guess budget.
- N03317 **Error reply answered by error reply forms traffic loop**: A server answers any inbound message with an error reply, including messages that are themselves replies or error replies. When an attacker can make two such servers, or one server and its own address, address each other (for example with a spoofed source address), the error replies trigger further error replies indefinitely, consuming bandwidth and CPU.
- N03316 (under M021) **Regex alternation outside group defeats anchored match**: A pattern meant to match a whole value is built by adding start and end anchors around it by string concatenation without grouping its alternatives. Alternation has the lowest precedence, so the anchors bind only to the first and last branches and the middle branches are matched as substrings or prefix/suffix matches.
- N03315 **Undo path omits one state component**: A reverse operation that undoes a state change (fork revert, removal, logout) cleans up most of the state the forward operation created but skips one component. The leftover data stays in memory and is later committed to persistent storage with the next finalized change, so the stored state diverges from what the reverted history implies.
- N03314 (under M010) **Aliased operator input and output accepted by model validator**: A model or graph validator checks shapes and types of operator operands but does not reject an operator that uses the same tensor as both an input and an output. The native kernel assumes these buffers are distinct, so it reads and writes through overlapping storage, causing memory corruption or a crash.
- N03313 (under M014) **Allow predicate evaluated before deny list**: A filter holds an explicit deny list and a dynamic allow predicate but evaluates the allow predicate first and accepts an element on its positive result. Deny entries are consulted only when the predicate declines, so an element that the deny list names is admitted whenever the predicate approves it.
- N03312 (under M020) **Revocation bypasses authorization cache because update path skips invalidation**: A cached identity object holds the user's privileges and is consulted before the source of truth. A code path that writes revocations to the store without invalidating the cache leaves the stale privileges in effect until the cache entry expires.
- N03311 (under M016) **Stale link from an unverified account survives verification upgrade**: An account created by an unverified attacker-controlled identity keeps its external identity link when the account later becomes verified by a different party. The upgrade preserves the attacker's link, so the attacker retains access after the victim verifies the same address.
- N03310 (under M014) **Restricted expression evaluator invokes zero-argument methods in read-only mode**: A read-only evaluation mode is meant to forbid side effects, but its allowed-method check permits any zero-argument method on reachable objects. Invoking such a method runs application logic that the read-only policy was meant to exclude.
- N03309 (under M019) **Allowed query language clause evaluates environment-reading function**: An allowlist approves a command because its explicit dangerous keyword is blocked, but the same interpreter exposes an alternate syntax that reads environment or process state. The denylist covers one spelling of the capability and not its equivalent, so approved input discloses secrets the policy meant to hide.
