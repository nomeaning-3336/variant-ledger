# Ledger build progress

Updated 2026-12-09 02:36 UTC, round 25, phase A (Savant decides every advisory).

- Advisories done: 2,443 of 33,404 (7.3%), 352 per hour this run, about 88 hours to go
- Registry: 24 starting entries + 799 new
- Outcomes: 2,068 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 74 too vague, 5 failed (retried on the next start)
- Last 600 advisories Savant decided: 26% needed a new entry; Snap's confident matches agreed with Savant 91% of the time (n=118)
- Savant tokens: 96.1M in, 7.5M out ($13.37 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (95): Request parameter reflected into HTML without context-aware encoding
- M019 (89): Attacker data reaches an interpreter
- M017 (85): Object reference not checked against the caller (IDOR)
- N00001 (74): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (61): State-changing action authorized only by ambient session credential
- N00062 (38): Privileged endpoint omits caller permission check
- N00074 (37): Persisted configuration label rendered as live HTML
- N00223 (36): Protection applied on one entry point to an operation but missing on a sibling entry point
- M018 (29): Server fetches an attacker-influenced URL (SSRF)
- N00293 (25): Unbounded online credential guessing
- N00309 (25): Dangling delegation to an unclaimed third-party namespace
- N00363 (24): Request parameter interpolated into executable script context
- N00018 (22): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00205 (19): Open redirect through an unvalidated destination parameter
- N00227 (19): Untrusted URL emitted as link target without scheme restriction
- N00260 (19): Stored XSS through unescaped uploaded file or directory name
- N00335 (19): Stored author content rendered unescaped in an administrative listing
- N00312 (18): Sensitive service reachable from untrusted networks with anonymous access enabled
- M003 (16): Invariant enforced only by the honest client
- N00206 (16): External entity resolved from untrusted XML

## Newest entries

- N00799 (under M023) **Concurrent in-place mutation of a shared buffer causes double free**: A mutable buffer object is shared between two concurrent workers, and one worker runs an in-place operation that releases or reallocates the object's internal storage while the other worker still reads or writes that storage. The object's lifetime bookkeeping is not synchronized with the mutation, so the storage is used after release and later released a second time.
- N00798 **Second release of a state entry left live by an invalid-value error path**: A native deserializer dispatches on markup and keeps a stack of typed state entries. The handler for one element pushes an entry and then feeds in-band attribute data to a shared value processor; when the value is not one of the accepted literals, that processor destroys the entry's payload and frees a member but leaves the entry on the stack with its type unchanged. The element's text content later reaches the same processor through a character-data callback, which acts on the same entry and frees the member a second time, corrupting the allocator's free list.
- N00797 **Compromised credential never revoked**: Authentication validates only the secret presented, not the security state of that secret: after a credential store is compromised, the affected accounts' secrets are never rotated and no revocation epoch, forced reset, or compromised-credential check invalidates the leaked ones. The leaked identifier/secret pair therefore remains a working authenticator indefinitely, even after the exploitable software has been patched.
- N00796 (under N00044) **Exported component interpolates caller-supplied URI into browser-view HTML**: An exported application component takes a caller-supplied URI from an intent and concatenates it, without escaping, into an HTML document string that is loaded into a script-enabled embedded browser view. A quote in the URI terminates the attribute it lands in, so the caller adds event-handler attributes and script runs inside the view together with any JavaScript bridge the component exposes.
- N00795 (under M024) **Schema introspection enabled on a public API endpoint**: An API runtime provides a built-in introspection query that returns its complete schema, and the deployment leaves it enabled for untrusted clients. The response enumerates types, fields, query operations, mutations and directives, so the attacker learns the exact names of data-reading and state-changing operations and targets them instead of guessing. Introspection is a development aid, so its exposure removes the obscurity that was the only protection around operations that are not individually authorized.
- N00794 (under M019) **Request-selected method name reaches dynamic dispatch on an unscoped data relation**: A request parameter is used directly as the method name in a dynamic-dispatch call on a server-side object, guarded only by a capability test (does the receiver respond to it) instead of an allowlist, so the attacker invokes any method the receiver exposes. When the receiver is a data-access relation and the dispatch runs before the caller's authorization scope is chained onto that relation, destructive methods that delete, destroy or mass-update rows act on the entire stored data set rather than on the caller's authorized subset.
- N00793 (under N00315) **SPF DNS-lookup limit exceeded**: A domain's SPF record contains more than the ten DNS-lookup-triggering mechanisms allowed by the specification (for example several include or mx terms), so a compliant evaluator returns PermError instead of a pass or fail result. The domain's sender authorization is therefore not applied, leaving mail that claims the domain unauthenticated.
- N00792 **Statistical keystream bias in a negotiated stream cipher**: A transport still offers a stream-cipher suite whose keystream carries statistical biases, and the same secret plaintext is encrypted repeatedly under one key. An attacker who captures many records exploits those biases to recover plaintext bytes, so confidentiality fails even though the suite is labeled high strength.
- N00791 (under M003) **Premium resource applied from client-supplied identifier without entitlement check**: An endpoint that applies or consumes a catalog resource takes the resource identifier from the request and acts on it without consulting the caller's entitlement (purchase, ownership or license) for that resource. The restriction to entitled resources is enforced only by the user interface, so substituting the identifier of an unpaid premium resource for a free or owned one produces the premium result for a user who never acquired it.
- N00790 (under M004) **Unvalidated negative offset in buffer search**: An API that searches or slices a buffer accepts a caller-supplied offset and applies it to the buffer's base pointer without checking it against the buffer's length. A negative offset moves the starting position before the buffer, so the operation reads memory outside the allocation, and its result reveals whether that memory matched the searched content.
- N00789 (under M004) **Negative length from a failed initialization used as copy size**: An initialization routine for a multi-output cryptographic operation reports failure only through its return value while writing a negative sentinel into the per-output length array. The caller consumes that length as the byte count of a memory copy without checking it, so the negative signed value is converted to a huge unsigned size and the copy overruns the destination allocation.
- N00788 (under N00005) **Label copy bounds-checked against destination but not source after pointer indirection**: A name parser follows in-packet compression pointers, validating the read index only one byte at a time against the packet length. Before copying a length-prefixed label to the output buffer it checks remaining space in the output buffer but never checks that the label's bytes lie within the input packet, so a pointer chain that lands the index at the end of the packet makes the copy read past the input buffer.
- N00787 (under M002) **Stored format selector bypasses output sanitization**: Content is persisted together with a client-supplied format or type label, and the render path dispatches on that stored label to choose a formatter. The label is never restricted to the formats that apply output sanitization, and a label that resolves to a raw string formatter is invoked as-is, so attacker-authored markup is stored and later emitted as live HTML.
- N00786 (under N00563) **Escaped CSS decodes back into live markup**: Markup metacharacters inside a style block are neutralized with backslash CSS escapes instead of being removed or rejected, so the content looks inert to a filter that only inspects literal characters. The CSS parser later decodes those escapes back into angle brackets, slashes, quotes and spaces, and the decoded text is placed into the HTML document, where it terminates the style element and is parsed as attacker-chosen elements carrying event handlers.
- N00785 **Allocation sized by one peer-declared length, copy driven by another**: A protocol message declares the size of a cryptographic object (for example a key's bit length) and separately carries that object's encoded bytes together with their own length. The receiver allocates a buffer from the declared size, then writes the encoded bytes into it without checking that the encoding fits, so a peer who declares a small size but sends a longer encoding overflows the heap allocation.
