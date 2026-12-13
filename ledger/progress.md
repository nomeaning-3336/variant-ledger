# Ledger build progress

Updated 2026-12-13 19:08 UTC, round 136, phase B (Snap settles its confident matches). Imported 43 new entries from the batched Savant workers.

- Advisories done: 32,445 of 33,448 (97.0%), 0 per hour this run
- Registry: 24 starting entries + 5,043 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 14,138 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,190 too vague, 2 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1120): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (815): Request parameter reflected into HTML without context-aware encoding
- M019 (709): Attacker data reaches an interpreter
- N00223 (627): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (476): Object reference not checked against the caller (IDOR)
- N00062 (466): Privileged endpoint omits caller permission check
- N01471 (408): Persisted form fields rendered as live HTML
- N00050 (343): State-changing action authorized only by ambient session credential
- N00018 (328): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00154 (327): Raw sensitive value copied into a secondary output
- M018 (300): Server fetches an attacker-influenced URL (SSRF)
- N00206 (263): External entity resolved from untrusted XML
- N00335 (208): Stored author content rendered unescaped in an administrative listing
- N00203 (203): Malicious package published under a name consumers install
- N00205 (200): Open redirect through an unvalidated destination parameter
- N00034 (186): Special key in dynamic assignment reaches prototype accessor
- N00010 (174): Code or resource fetched over an unauthenticated channel
- N00215 (171): Framing character in attacker value splits an output record
- N00227 (161): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N05043 **Untrusted date text aborts the platform date parser**: A value taken from an HTTP header that carries a date is passed to the platform's date-parsing routine without being constrained to a valid date grammar. For certain crafted inputs that routine aborts the runtime instead of returning an invalid-date result, so the whole serving process terminates.
- N05042 **Pending penalty evaded by moving the penalized resource**: A liability such as a slashing penalty is applied at settlement time to whatever stake is currently delegated, instead of being recorded against the stake when the offense is committed. Moving or re-delegating the stake before the penalty lands leaves nothing to penalize, so the offending delegation escapes the penalty while the validator's record stays unchanged.
- N05041 (under M023) **Authorization state not revalidated after an asynchronous wait**: A security decision (shared lock or permission state) is read before an asynchronous callback that may suspend for an arbitrary time, and the guarded action then runs using the value captured earlier. Another party changes the shared state during the suspension, but nothing re-reads it, so the action completes under conditions that a fresh request would be refused.
- N05040 (under M015) **Renewal credential not bound to the token it renews**: A token-renewal path verifies a presented client certificate only against its certificate authority or role, instead of binding it to the certificate and role that originally created the token. An attacker who holds the token or its accessor and a sibling certificate from the same authority can renew the token and extend the lifetime of its leases.
- N05039 (under M010) **Boundary-equality acceptance in settlement validation**: A settlement or close handler checks a submitted voucher amount with a strict inequality against the amount already settled, so a voucher exactly equal to the settled amount passes even though it commits no new funds. The caller can therefore close or grieve the channel without paying anything.
- N05038 (under M007) **Signed token serialization confusion**: A self-contained token has more than one legal serialization, and the component that verifies the signature and the component that reads the claims parse different representations of the same token. An attacker who holds one valid token can re-encode or mix its representations so that the verified signature covers a different claim set than the one the application consumes.
- N05037 (under M024) **Abstract-namespace IPC socket without peer authentication**: A privileged local service binds an abstract-namespace IPC socket, which has no filesystem inode or permission bits, and dispatches requests without checking peer credentials or a shared secret. Any local principal that can enumerate the socket can invoke operations that read files or otherwise act with the service's authority.
- N05036 (under M002) **Overwrite confirmation exempted by attacker-chosen filename prefix**: A receive path skips its overwrite, resume or rename confirmation when the incoming file name starts with a reserved prefix that is meant to identify internal text-transfer artifacts. The sender controls the name, so an ordinary transfer claims the exemption and an existing destination is truncated, overwritten or replaced by a symlink without user approval.
- N05035 (under M007) **Integrity check and policy check parse the request differently**: A request's integrity is verified over the raw input while a security policy is evaluated over a separately parsed parameter set. When a parsing limit silently drops a parameter, the integrity check still covers it but the policy sees it as absent and treats absence as no restriction.
- N05034 (under M024) **Agent-to-controller message reads caller-named paths**: A privileged controller accepts a filesystem path from a less-trusted agent in a protocol message and parses files under that path with the controller's own filesystem access. The request is not bound to content the agent is allowed to supply, so the agent reads files that are private to the controller.
- N05033 (under N00041) **Stored callback name validated only by existence**: A configuration surface stores a function name that is later invoked as a callback. The only check is that the function exists, so any built-in or user-defined function, including one that runs operating-system commands, can be attached and is invoked with attacker-influenced arguments.
- N05032 (under M007) **Limit-error abort skips stateful table updates and desynchronizes peers**: A stateful protocol decoder shares compression or header-table state with its peer. On exceeding a size limit it stops parsing the rest of a frame, so table mutations the sender already applied are never applied locally and later messages decode against divergent state. When the decoder sits in a proxy, a later client's fields can be interpreted as another client's.
- N05031 (under M007) **Dialect-specific comment lexing mismatch between SQL validator and engine**: A security validator tokenizes attacker-supplied statements with a generic lexer whose single-line comment rules differ from those of the database engine that executes them. The engine runs the original statement text, so text the validator discards as a comment is executed as an additional statement.
- N05030 (under M011) **Entry-count cap without aggregate size cap**: A stream reader limits how many entries a peer-supplied structured payload may contain, but does not limit the total byte size of the variable-length strings carried by those entries. A peer stays within the entry count while making each entry very large, so memory retained during decoding grows with the peer's declared string lengths rather than with the request or a configured bound.
- N05029 **Undrained child output pipe blocks the worker**: A worker subprocess is started with one of its output streams connected to a pipe that the parent never reads. Once the worker writes more than the pipe buffer holds, the write blocks before the worker can produce the result the parent is waiting for, and the parent waits indefinitely.
