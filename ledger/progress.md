# Ledger build progress

Updated 2026-12-14 08:43 UTC, round 144, phase B (Snap settles its confident matches). Consolidated: 3 entries folded into 3 and 3 re-parented after a whole-registry check.

- Advisories done: 33,448 of 33,448 (100.0%), 0 per hour this run
- Registry: 24 starting entries + 5,126 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 15,082 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,249 too vague, 0 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1125): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (835): Request parameter reflected into HTML without context-aware encoding
- M019 (737): Attacker data reaches an interpreter
- N00223 (658): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (484): Object reference not checked against the caller (IDOR)
- N00062 (480): Privileged endpoint omits caller permission check
- N01471 (432): Persisted form fields rendered as live HTML
- N00050 (343): State-changing action authorized only by ambient session credential
- N00154 (332): Raw sensitive value copied into a secondary output
- N00018 (329): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (316): Server fetches an attacker-influenced URL (SSRF)
- N00206 (270): External entity resolved from untrusted XML
- N00335 (211): Stored author content rendered unescaped in an administrative listing
- N00203 (205): Malicious package published under a name consumers install
- N00205 (201): Open redirect through an unvalidated destination parameter
- N00034 (186): Special key in dynamic assignment reaches prototype accessor
- N00010 (174): Code or resource fetched over an unauthenticated channel
- N00215 (172): Framing character in attacker value splits an output record
- N00227 (163): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N05129 (under N03510) **Iterator reference outlives container mutation**: A collection exposes references to its elements through an iterator or accessor. A mutating operation removes or frees an element while a previously returned reference remains usable, so a later access reads freed or reused memory.
- N05128 (under N00005) **Untrusted header offset and count used to form a native slice**: A native parser trusts an offset and entry count from an untrusted binary header, adds the offset to the buffer base, and constructs a typed slice of the declared count without checking that the resulting span lies inside the input. A malformed header can therefore make the slice point at an arbitrary address, causing a crash or memory disclosure.
- N05127 **Connection identity lookup keyed on ports without addresses**: An identification service resolves the account behind a TCP connection from the local and remote port numbers alone, ignoring the addresses that make the tuple unique. Because the port space is small and common peer ports are predictable, an unauthenticated network party can enumerate the range and obtain account identifiers; distinct connections sharing a local port also receive the first connection's identifier.
- N05126 (under M011) **Unbounded range-request multiplicity and overlap**: A file-serving handler honors a client-supplied range header and performs allocation or repeated reads for each requested range without bounding the range count or coalescing overlapping ranges. Many ranges, or wide overlapping ranges, therefore multiply work and memory far beyond the size of the request.
- N05125 (under M019) **In-band code directives in a driver connection URL**: A caller-editable connection URL is handed to a database driver as ordinary configuration, but the driver's URL grammar accepts in-band directives that execute SQL or host code during connection setup. A user who can set the URL therefore runs attacker-chosen code inside the service process with the service's privileges.
- N05124 (under N05104) **Lower-trust configuration promoted into the trusted namespace**: A configuration merge adopts a security-relevant setting from a lower-trust extension layer whenever the trusted application layer leaves that setting unset, so the extension's value occupies the trusted layer's namespace. Restrictions enforced against the layer a setting appears to come from, rather than against the merged result, are therefore bypassed. The adopted value then selects a filesystem location that is mounted and added to the roots a script sandbox may read, turning configuration influence into file disclosure and module loading.
- N05123 (under M007) **Emulator path handling diverges from deployed service**: A local emulator of a deployed service normalizes request paths differently from the real service, so a route addressed with a trailing separator is denied locally while the deployed environment serves it. A developer who validates access control against the emulator concludes that the route is protected when it is not.
- N05122 (under M019) **Unresolved dynamic lookup compiles attacker object as program AST**: A dynamic partial or resource lookup accepts an attacker-supplied object that duck-types the resolver's expected marker, so the resolver returns it and the invoker treats the missing callable as 'not compiled yet'. The runtime then hands the object to the template compiler, which reads its fields as AST nodes and emits executable source from them.
- N05121 (under M021) **Scalar allowlist option falls back to substring membership**: An allowlist option is documented as an array of permitted names but its runtime type is never validated. When a single string is supplied, the membership test becomes that string's substring search, so a name that merely contains an allowed name passes the allowlist.
- N05120 (under M011) **Permanent failure retried without backoff**: An operation that fails for a deterministic reason is retried immediately by a retry mechanism that does not distinguish permanent from transient errors and applies no backoff or effective attempt bound. Every attempt repeats the identical failure and writes a log record, so log volume and storage consumption grow without bound until the disk is exhausted.
- N05119 **Descriptor flag cleared by a dependency disables I/O wakeups**: A dependency call on an open file descriptor clears its non-blocking flag and disables the runtime's event-driven I/O polling for that file. Tasks blocked on the descriptor that rely on a deadline or on Close() to be interrupted are then never woken, so they stay blocked and their resources leak.
- N05118 (under M016) **Prior-instruction context trusted for current authorization**: A privileged operation decides whether an invocation is authorized by inspecting the program identifier or success status of the instruction immediately preceding it, rather than the caller or operation actually being executed. An attacker who can reach the operation through a nested invocation arranges a benign successful instruction before it, so the check passes and the operation applies to an attacker-chosen target.
- N05117 (under N00082) **Archive-wrapped executable upload bypasses outer type validation**: An upload endpoint blocks direct executable file types but accepts an archive and extracts its members into a directory the server later loads or executes, without validating member extensions or content. A user who can submit the archive therefore gets executable code installed under an allowed outer file type.
- N05116 (under M019) **Eval-capable regex replacement on attacker-controlled string**: A regular-expression replacement operation uses an evaluation modifier, so the replacement text is interpreted as code instead of being inserted literally. The application's delimiter choice lets an attacker-controlled string reach that replacement path and execute.
- N05115 (under M024) **Interactive action trusted without producer verification**: An interactive action embedded in user-created content is accepted by the server as if it were produced by a privileged integration. The endpoint behind the action runs with the viewer's linked-service authority, so an unprivileged author can compose an action that a victim triggers. The missing check is that the action's creator or provenance matches the trusted integration.
