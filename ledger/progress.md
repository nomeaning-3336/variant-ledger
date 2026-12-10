# Ledger build progress

Updated 2026-12-10 16:51 UTC, round 54, phase B (Snap settles its confident matches).

- Advisories done: 9,131 of 33,448 (27.3%), 1,184 per hour this run, about 21 hours to go
- Registry: 24 starting entries + 1,937 new
- Outcomes: 6,586 decided by Savant, 466 settled by Snap, 970 decided by Claude Haiku 5.5, 548 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 260 too vague, 4 failed (retried on the next start)
- Last 600 advisories Savant decided: 20% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=9)
- Savant tokens: 705.6M in, 24.2M out ($82.68 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (384): Request parameter reflected into HTML without context-aware encoding
- M019 (293): Attacker data reaches an interpreter
- M017 (247): Object reference not checked against the caller (IDOR)
- N00001 (231): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (156): State-changing action authorized only by ambient session credential
- N00223 (135): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00309 (121): Dangling delegation to an unclaimed third-party namespace
- N00062 (107): Privileged endpoint omits caller permission check
- M018 (96): Server fetches an attacker-influenced URL (SSRF)
- N00227 (76): Untrusted URL emitted as link target without scheme restriction
- N00363 (76): Request parameter interpolated into executable script context
- N00205 (73): Open redirect through an unvalidated destination parameter
- N00312 (71): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00074 (69): Persisted configuration label rendered as live HTML
- N00335 (67): Stored author content rendered unescaped in an administrative listing
- N00215 (65): Framing character in attacker value splits an output record
- N00293 (63): Unbounded online credential guessing
- N00260 (62): Stored XSS through unescaped uploaded file or directory name
- N00018 (61): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00034 (61): Special key in dynamic assignment reaches prototype accessor

## Newest entries

- N01937 **User opt-out preference not consulted by authorization check**: A user stores a preference that restricts how other principals may interact with them, and the interface honours it. The server-side authorization for the restricted action never reads that preference, so any other ordinary principal can still perform the action against the user.
- N01936 **Assignment through pointer drops uninitialized prior value**: A container initializes new slots by assigning through a pointer into storage that was allocated but never constructed. Assignment semantics first destroy the existing value, so the destructor runs on indeterminate bytes, which is undefined behavior that can corrupt the heap or free garbage.
- N01935 (under M014) **Caller-selected boolean connective weakens injected guard predicate**: The server appends a mandatory visibility predicate to a caller-built filter and then combines the two with a logical connective the caller can choose. Selecting the weaker connective turns the guard into one alternative instead of a constraint, so the caller reaches objects the guard was meant to hide.
- N01934 (under M014) **Restriction covers one of several equivalent reference attributes**: A filter restricts a reference-bearing attribute (one that names an external resource) by checking one attribute spelling, while the consuming engine accepts an equivalent spelling of the same attribute. The unchecked spelling lets an attacker point an allowed element at a resource the restriction was meant to exclude.
- N01933 (under N00153) **Write follows attacker-planted symlink in project directory**: A tool writes a secret or configuration file at a fixed name in the current project directory using a plain following write, without checking whether that path is a symbolic link. A directory author who places a symlink at that name redirects the write to any file the running user can write, and the content written is attacker-influenced data from the tool's own input.
- N01932 (under M008) **Stored dangerous property unflagged for privileged editor**: A low-privilege author stores a dangerous property (executable script, query code, or display code) inside a document definition. When a privileged user later edits or saves that document, the edit interface does not analyze or warn about the dangerous property, so the privileged user's rights are used to run attacker code without an approval step.
- N01931 (under N00223) **Unrelated component disables response security policy globally**: A component that is loaded for one feature mutates shared response-header configuration so that a security policy header (such as Content-Security-Policy) is removed for every static or directory response served afterwards. Other content served by the same process then loses the protection, while the configuration still appears to enable it for its owner.
- N01930 (under M010) **Zero peer-declared size leaves writer pending forever**: A peer declares a static size, capacity or packet limit as zero during session setup. The writer derives its per-write chunk as the minimum of that limit, the flow-control window and the buffer length, so the chunk is always zero and the writer waits on a flow-control event that can never make the chunk nonzero. The write neither completes nor returns an error.
- N01929 (under N00061) **Post-generation validity filter shrinks random output space**: A generator produces random strings and then applies an acceptance filter, such as a regular expression requiring a character class, that is written for a different length or intent. For some lengths the filter excludes most of the possible outputs, so the effective entropy is far below what the requested length suggests even though the underlying random source is sound.
- N01928 (under M014) **Verification algorithm selected by untrusted input, not bound to key type**: The verifier takes the signature algorithm identifier from the untrusted signed object and dispatches to the verification routine for that algorithm without checking that the algorithm matches the type of the trusted key. A key of one algorithm family is then interpreted under another family's verification math, so a valid-looking signature can be produced without the private key.
- N01927 **Sandbox boundary marshaling falls back to host identity**: A sandbox converts values flowing from host to guest through a conversion function. When no mapping exists for the value's prototype, the conversion returns the original host object instead of a proxy or copy, so guest code receives a live reference with host identity. The guest can then pass the object to host-side identity checks and mutate its state.
- N01926 (under M023) **Cancelled pipelined request leaves unread reply on pooled connection**: A client cancels an in-flight request after sending it but before reading the reply, then returns the connection to a pool with the peer's reply still pending. The next request on that connection reads the stale reply as its own response, so replies are attributed to the wrong request.
- N01925 (under N00215) **Non-newline grammar delimiter in a structured header field**: A writer neutralizes only record-framing characters (carriage return, line feed, NUL) in a name it places inside a bracketed or quoted header, but writes the name verbatim. A grammar character such as a closing bracket or quote closes the header on the same line and opens a new section or key that the consumer parses as a trusted directive, so no line break is needed.
- N01924 **Moved-from callback invoked on error path**: An asynchronous operation moves its completion callback into a cleanup wrapper, then a fallible setup step on an earlier path reports its error through that same callback. The callback has already been moved from, so the error path invokes an empty or invalid object and reads state that the wrapper already released, producing undefined behavior, a crash, or a leak.
- N01923 (under M017) **Operator precedence drops scope predicate in lookup**: A lookup that should be restricted to the caller's scope combines its scope predicate with other conditions using boolean operators without explicit grouping. Operator precedence then lets the other condition stand alone, so the query returns a record from outside the caller's scope.
