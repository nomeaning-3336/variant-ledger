# Ledger build progress

Updated 2026-12-08 14:34 UTC, round 2, phase A (Savant decides every advisory). Stopped: STOP file found.

- Advisories done: 100 of 26,295 (0.4%), 432 per hour this run, about 61 hours to go
- Registry: 24 starting entries + 54 new
- Outcomes: 99 decided by Savant, 0 settled by Snap, 1 too vague, 0 failed (retried on the next start)
- Last 100 advisories Savant decided: 56% needed a new entry; Snap's confident matches agreed with Savant 96% of the time (n=24)
- Savant tokens: 0.3M in, 0.3M out ($0.18 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (16): Attacker data reaches an interpreter
- N00001 (8): Unnormalized user-controlled path component reaches a filesystem operation
- M024 (5): Privileged interface reachable by untrusted callers
- M017 (4): Object reference not checked against the caller (IDOR)
- N00024 (3): Compromised publisher identity ships code under a trusted name
- M007 (2): Parser differential
- M011 (2): Charged cost doesn't bound actual work
- M018 (2): Server fetches an attacker-influenced URL (SSRF)
- N00009 (2): Client-controlled forwarding header trusted as peer identity
- N00027 (2): Unbounded request body buffered before size validation
- N00050 (2): State-changing action authorized only by ambient session credential
- M020 (1): Cache key omits an input that changes the response
- M021 (1): Identifier validated by prefix or substring
- N00002 (1): Inherited property returned for attacker-controlled dictionary key
- N00003 (1): Port-only traffic dispatch when destination address is unset
- N00004 (1): Local-only service defaults to a wildcard listen address
- N00005 (1): Native parser reads out of bounds on untrusted source
- N00006 (1): Validation before defaulting
- N00007 (1): Externally held lock blocks recovery past the deadline
- N00008 (1): Output buffer sized by an estimate that doesn't bound variable-length encoded output

## Newest entries

- N00054 (under M018) **Stored secret attached to caller-controlled outbound request**: An endpoint that tests or validates connectivity accepts both a destination URL and a credential reference from the caller. It performs the outbound request to that destination authenticated with the referenced stored secret, without checking that the caller may use that credential and without restricting where the request may go. A caller with minimal access who knows a credential identifier captures the secret by pointing the destination at a server they control.
- N00053 **Unconditional thread-safety trait implementation on a generic wrapper**: A wrapper type that is generic over an inner type implements a thread-safety auto trait (Sync or Send) for every instantiation without requiring the inner type to implement that trait. The wrapper also exposes the inner value through an accessor, so safe code can construct a wrapper around a non-thread-safe inner value and share or move it across threads, bypassing the compiler's thread-safety checks and causing data races.
- N00052 (under M007) **Second decode after routing diverges from the path middleware checked**: The framework decodes the request path once for routing, and a downstream handler such as static file serving decodes it again. A malformed or double percent-encoded sequence survives the first decode, so the router and prefix middleware match the encoded form while the handler resolves the decoded form. Middleware mounted on the prefix never runs for the resource that is actually served.
- N00051 (under M010) **Metadata-only operand exemption admits null-backed data**: A validator rejects operands whose data buffer is null while their byte count is nonzero, but exempts one operand position on the grounds that it carries only shape or metadata. The consumer reads those shape values from the same buffer, so the null pointer the validator accepted is dereferenced.
- N00050 **State-changing action authorized only by ambient session credential**: A state-changing endpoint authenticates a request solely from a cookie the browser attaches automatically, with no per-request proof of intent (CSRF token, origin check, or re-confirmation). Any page the authenticated victim visits can therefore submit the action with the victim's authority.
- N00049 (under M016) **Subscription event delivery bypasses per-object permission filters**: A subscription stream is authorized when it is opened, but the events pushed to it are produced by a separate data path that does not re-evaluate the per-object or per-field permission filters against each event payload, especially filters that depend on the current user. The subscriber then receives data for objects and fields that a normal read request from the same user would be denied.
- N00048 **Pointer cast assumes unspecified memory layout**: Code treats one type as having the same memory layout as another and casts pointers between them instead of converting fields explicitly. The language does not guarantee that layout, so a change in either type's representation silently turns the cast into invalid memory access.
- N00047 (under M018) **Egress filter scoped to the in-process client**: A service restricts outbound requests only inside its own HTTP client, then delegates document conversion or rendering to a separate process that resolves embedded external references using its own network stack. Attacker-supplied document content therefore reaches arbitrary destinations even though the service's own fetches are filtered.
- N00046 **Stale pointer left by conditional reset**: A pointer or size variable is reset only on some code paths. When the memory it refers to is freed and reused, a later bounds computation evaluates the stale value instead of the current buffer, so an out-of-range write can occur or uninitialized data can be disclosed.
- N00045 **Plaintext credential retained on the persisted user record**: An authentication path receives the user's plaintext password to verify it against an external identity provider, and the same value is assigned onto the user object that is then persisted. The field is never cleared after the check, so the reusable plaintext password is written to the backing store instead of being discarded once authentication completes.
- N00044 (under M019) **Request parameter reflected into HTML without context-aware encoding**: A request parameter is embedded into a generated HTML response without escaping suited to the context where it lands, so markup and script supplied in the parameter are parsed as live content by the victim's browser. The resulting script runs in the origin of the vulnerable application, giving it access to the victim's session and page data in that origin.
- N00043 (under M016) **Sandbox confinement bypass via repository path indirection**: A sandbox limits filesystem operations to a base directory but validates a checkout path before repository metadata and symlinks are resolved. A worktree name that collides with the repository's metadata directory, or a path that resolves through a symlink, makes the effective location fall outside the sandbox. A repository-configured hook then runs during the checkout operation and writes a shell startup file in the user's home directory, so attacker code executes outside the sandbox when a shell starts.
- N00042 **Alternate accessor skips policy-checked attribute lookup**: A sandboxed runtime denies dangerous attributes by intercepting attribute lookup in its environment. A filter or helper that accepts an attribute name resolves it with a raw lookup instead of the intercepted one, so an attribute the sandbox explicitly blocks (for example a string's format method) is returned unchecked and can be invoked to escape the sandbox.
- N00041 (under M019) **Attacker-selected class or behavior instantiated from request configuration**: A configuration surface accepts a class or behavior name together with its property values from an untrusted request and instantiates it without restricting the name to an allowlist. Any autoloadable class can be selected with attacker-chosen properties, so existing gadget chains in the application's dependencies run during construction or later use, turning a configuration privilege into code execution.
- N00040 **Secret cleared from runtime view but retained in process memory**: A sandbox removes secrets from the process's runtime environment table, but the original bytes remain in the process address space. An interface that exposes the initial environment block still returns the secret, so the confidentiality guarantee only holds once the process image is replaced.
