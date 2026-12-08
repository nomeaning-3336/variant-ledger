# Ledger build progress

Updated 2026-12-08 23:31 UTC, round 21, phase A (Savant decides every advisory).

- Advisories done: 1,658 of 33,404 (5.0%), 215 per hour this run, about 148 hours to go
- Registry: 24 starting entries + 592 new
- Outcomes: 1,301 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 56 too vague, 11 failed (retried on the next start)
- Last 600 advisories Savant decided: 34% needed a new entry; Snap's confident matches agreed with Savant 90% of the time (n=144)
- Savant tokens: 43.9M in, 4.7M out ($6.74 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (70): Attacker data reaches an interpreter
- M017 (62): Object reference not checked against the caller (IDOR)
- N00001 (62): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (57): Request parameter reflected into HTML without context-aware encoding
- N00050 (36): State-changing action authorized only by ambient session credential
- N00074 (31): Persisted configuration label rendered as live HTML
- N00062 (26): Privileged endpoint omits caller permission check
- M018 (24): Server fetches an attacker-influenced URL (SSRF)
- N00223 (24): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00018 (19): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00205 (15): Open redirect through an unvalidated destination parameter
- N00293 (15): Unbounded online credential guessing
- N00309 (14): Dangling delegation to an unclaimed third-party namespace
- N00312 (14): Sensitive service reachable from untrusted networks with anonymous access enabled
- M003 (13): Invariant enforced only by the honest client
- M011 (12): Charged cost doesn't bound actual work
- N00335 (12): Stored author content rendered unescaped in an administrative listing
- N00363 (11): Request parameter interpolated into executable script context
- M004 (10): Unbounded arithmetic reaches a special value
- M007 (10): Parser differential

## Newest entries

- N00592 **Empty input success leaves output pointer uninitialized**: A function that fills a caller-provided output pointer writes it only when the input actually carries data; for an empty input it still reports success, leaving the caller's uninitialized pointer untouched. The caller then passes that pointer to an operation that dereferences it (a string search), so the process crashes.
- N00591 (under M019) **Script execution from locally modifiable web content**: An embedded browser view renders locally stored HTML with scripting enabled, while the stored content lives in a location other local applications or processes can write. A local attacker modifies the markup to inject script, which executes in the vulnerable application's presentation context and can access or exfiltrate data available to that view.
- N00590 (under N00207) **Password recovery revives a removed account**: An account that has been removed remains resolvable by its login identifier, and the password-recovery flow neither checks the account's removed or disabled state nor refuses to issue a reset credential for it. Redeeming the reset link installs a new password, after which the removed account authenticates normally.
- N00589 (under M004) **Lock timeout measured on a settable wall clock**: A re-authentication or expiry gate computes elapsed time by subtracting a stored last-activity timestamp from the current wall-clock time and compares the result with a timeout. The wall clock is not monotonic and can be moved backwards by a local user or an attacker with device access, so the difference becomes small or negative and the gate treats the session as fresh even though real time has passed. A monotonic elapsed-time source removes the attacker's control over the interval.
- N00588 (under M004) **Overflowing start-plus-length bypasses slice bounds clamp**: A slice or substring routine validates a requested start and length by adding them and comparing the sum against the source length in fixed-width signed arithmetic. A large attacker-supplied length makes the sum wrap negative, so the comparison does not clamp the length; the unchecked length is then passed to the subsequence or copy path and used for memory access beyond the source.
- N00587 (under M002) **Spendable credit granted on a status reachable without payment**: A spendable credit (loyalty points, balance, entitlement) is granted when an order or transaction reaches a status that is assumed to mean payment has been collected. A different payment or fulfillment path sets the same status before any money is captured, so credit is issued for an unpaid order and is immediately spendable. The check looks only at the status value and never confirms that funds were captured or that the order will not be cancelled.
- N00586 **Cached interior pointer invalidated by callback reentrancy**: A loop caches a pointer and length into an object's internal buffer before invoking an attacker-supplied callback for each element. The callback can clear, free or reallocate that buffer, so the cached pointer dangles and the next iteration reads freed or reused memory and returns it to the caller.
- N00585 (under M024) **Protective intermediary bypassed by direct origin access**: A protective intermediary (reverse proxy, CDN, or web application firewall) is the only layer enforcing filtering, rate limiting, and availability protection, while the origin it fronts remains reachable at its own routable address and accepts connections from any source. Because the origin does not authenticate or restrict callers to the intermediary, an attacker who learns its address sends requests, including flooding traffic, directly to it and bypasses every protection the intermediary provides.
- N00584 (under M012) **Unbounded domain string overflows native library stack buffer**: A language binding forwards an attacker-controlled string (a locale or similar domain identifier) to a native library routine that assumes the domain's valid maximum length and copies the value into fixed-size stack storage. The binding never validates the length against that maximum, so the copy overruns the stack frame and corrupts control data such as the exception handler chain, turning the unchecked length into a controllable memory-corruption primitive.
- N00583 (under M019) **Shell metacharacter denylist misses command substitution**: A value controlled by a remote submitter is interpolated into a shell command string. A sanitizer removes a fixed set of shell metacharacters instead of quoting the value or rejecting it, so syntax it does not model, such as backtick or dollar-paren command substitution, is still interpreted by the shell. The filtered value is treated as safe and executed.
- N00582 (under M018) **Outbound fetch forwards the requester's cookies**: A server-side component fetches a URL supplied by the caller using an HTTP client that has been loaded with the incoming request's cookie jar. The client attaches every cookie the requester's browser sent to the outbound request, so the attacker-controlled destination receives the victim's session credentials along with the fetch.
- N00581 (under N00223) **Embargoed field disclosed early through a machine-readable export feed**: A value is deliberately withheld from the primary interface until a reveal condition such as a start time is met, but the redaction lives only in the display layer. A secondary machine-readable representation of the same data (calendar feed, RSS, JSON export, digest) is populated from the raw object, so the hidden value reaches anyone who consumes that representation before the reveal time.
- N00580 **Version-equality oracle from conditional status hint**: An endpoint that renders controls or details for an object accepts both an object identifier and a caller-supplied version identifier, and it conditionally emits a status notice (such as a pending-approval hint) whenever the supplied version is not the object's currently approved version. The presence or absence of that notice is an equality test against a hidden stored value, so walking the version identifier space reveals which version is approved even though no response field states it.
- N00579 (under M021) **Validation regex built from a string loses its escapes**: A security check compiles its matching pattern from an ordinary string rather than a pattern literal, so escape sequences meant for the pattern engine are consumed by the string layer and metacharacters such as the dot become wildcards. The pattern is also unanchored, so the check degenerates into a substring test and any identifier that merely embeds the trusted value passes, making a lookalike hostname indistinguishable from the genuine service.
- N00578 (under M024) **Unauthenticated built-in account-listing endpoint**: A framework's built-in API route that lists user accounts remains enabled with no authentication or authorization requirement. An unauthenticated caller retrieves usernames and profile fields for privileged accounts and uses the disclosed identifiers to target password guessing.
