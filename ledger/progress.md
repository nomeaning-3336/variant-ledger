# Ledger build progress

Updated 2026-12-13 20:39 UTC, round 139, phase B (Snap settles its confident matches). Imported 1 new entries from the batched Savant workers.

- Advisories done: 33,003 of 33,448 (98.7%), 0 per hour this run
- Registry: 24 starting entries + 5,064 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 14,673 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,213 too vague, 1 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1121): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (834): Request parameter reflected into HTML without context-aware encoding
- M019 (730): Attacker data reaches an interpreter
- N00223 (648): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (482): Object reference not checked against the caller (IDOR)
- N00062 (477): Privileged endpoint omits caller permission check
- N01471 (431): Persisted form fields rendered as live HTML
- N00050 (343): State-changing action authorized only by ambient session credential
- N00154 (332): Raw sensitive value copied into a secondary output
- N00018 (329): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (316): Server fetches an attacker-influenced URL (SSRF)
- N00206 (270): External entity resolved from untrusted XML
- N00335 (211): Stored author content rendered unescaped in an administrative listing
- N00203 (204): Malicious package published under a name consumers install
- N00205 (201): Open redirect through an unvalidated destination parameter
- N00034 (186): Special key in dynamic assignment reaches prototype accessor
- N00010 (174): Code or resource fetched over an unauthenticated channel
- N00215 (172): Framing character in attacker value splits an output record
- N00227 (163): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N05064 (under N02179) **Host extension functions enabled for untrusted stylesheets**: A stylesheet or transform engine processes a stylesheet supplied by an untrusted party with its host-extension mechanism still active, so namespace-qualified constructs in the stylesheet can call host-language classes and methods instead of performing pure transformation. Because the engine runs in-process, reaching a runtime or process-execution API from the stylesheet yields code execution with the rendering process's authority.
- N05063 (under N02760) **Expansion limits enforced on one entity source only**: A parser enforces entity-expansion limits (total expansions, expanded length, entity count and entity size) only for entities declared in a document type declaration, while numeric character references and predefined entities are replaced by a separate loop that performs no accounting. A document built entirely from numeric references therefore bypasses every configured limit and materializes output proportional to the number of references.
- N05062 **Composite argument size assumed uniform in code generation**: A code generator lays out function arguments on the stack assuming every element of a composite type occupies one machine word. For nested arrays or structs whose members are wider than a word, the emitted copy uses offsets and lengths that do not match the real layout, so the callee reads and writes past the intended slots and returns incorrect values or corrupts the stack.
- N05061 (under N00208) **Recursive decode of buffered sibling values exhausts the call stack**: A streaming decoder handles each complete value in a chunk by calling itself on the remainder of the chunk instead of looping. Call-stack depth therefore grows with the number of values in one chunk, so a chunk containing very many small valid values overflows the stack and aborts the process or stream.
- N05060 **Unavailable configured credential treated as unset**: Credential resolution decides whether a fallback credential may be used from the resolved value of the local credential rather than from whether that local credential was configured. A configured but temporarily unresolvable secret reference therefore looks absent, and a remote or default credential is selected instead of failing closed.
- N05059 **Token reuse detected but rotated successor not revoked**: A rotating bearer token is split into a stable identifier and a rotating secret. When a superseded secret is presented after rotation, the mismatch is recognized as token theft but only the client-side cookie is cleared; the server-side token record and the attacker's newly issued token remain valid.
- N05058 (under M007) **Strict boolean guard satisfied by alternate request decoder**: A security check admits an action only when a request flag is exactly the boolean true, assuming only the trusted form path can produce that value. An alternate request encoding is decoded by a parser that turns the textual value into a real boolean, so the same parameter satisfies the strict check while the request is processed through a different path that the check was meant to exclude.
- N05057 (under M007) **Scheme extraction disagrees with stream-wrapper resolution**: A guard decides whether a caller-supplied path names a stream wrapper by extracting its URL scheme with a parser that returns no scheme when the wrapper is written with an empty authority (extra slashes). The stream layer still treats the same value as that wrapper and opens the underlying archive, whose stored metadata can be deserialized.
- N05056 (under M022) **Own-property guard admits internal state fields in mass assignment**: A model assignment method accepts any key that is an own property of the instance, but persistence and identity state are themselves own instance properties. Attacker-supplied keys therefore overwrite internal flags such as whether the record is persisted or deleted, or the raw attribute store, so later operations take a branch the caller was never authorized to select.
- N05055 (under M022) **External URI keys reach internal object properties through dynamic setter**: Query keys from an attacker-supplied provisioning URI are forwarded to a dynamic property setter that decides assignability by checking whether the property exists, rather than by an allowlist of public parameters. Keys naming internal state overwrite it or violate typed-field invariants, corrupting the object or leaking uncaught type errors.
- N05054 (under M016) **Capability validated by identifier prefix and session action not enforced**: A composite capability token consists of a session identifier and a secret suffix, but validation resolves only the identifier before the separator and never compares the suffix, so any suffix is accepted for a live session. The action requested when the session was created is also not stored, and mutating routes check only the underlying resource capability, so a view-only session can perform writes.
- N05053 (under M016) **Untrusted child configuration paired with trusted parent credential scope**: A controller resolves a credential namespace and ambient-credential policy from a trusted parent reference, but takes the provider configuration from an untrusted child resource that the parent's solver-selection policy never approved. The child can therefore direct the parent's credentials to attacker-chosen endpoints and bypass zone, name or label restrictions. Existence of the child is sufficient because admission does not bind it to the parent or to a selected solver.
- N05052 (under M011) **Peer abort sequence deadlocks connection teardown**: A peer sends a crafted sequence of protocol reset or abort messages that drives connection handling into a deadlock. Each stuck connection leaves blocked threads behind, and because the sequence can be repeated on many connections, thread creation outpaces reclamation until the server's thread or memory resources are exhausted.
- N05051 (under N00044) **HTML-emitting helper does not escape caller-supplied values**: A helper that returns an HTML fragment interpolates caller-supplied values into text content, attribute values, or error-message markup without escaping them for the target context. A consumer that renders the returned string as HTML therefore parses attacker-influenced data as live markup or as additional attributes.
- N05050 (under N00105) **Multi-valued URL attribute validated as a single URL**: A sanitizer validates an attribute value as one flat URL, but the consuming markup engine gives that attribute ordered URI-list semantics because a sibling attribute selects a URL-bearing target. A leading safe element satisfies the scheme check while a later element carries a script scheme, which executes when the rendered link is activated.
