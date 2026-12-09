# Ledger build progress

Updated 2026-12-09 09:15 UTC, round 33, phase B (Snap settles its confident matches).

- Advisories done: 4,032 of 33,448 (12.1%), 249 per hour this run, about 118 hours to go
- Registry: 24 starting entries + 1,158 new
- Outcomes: 3,624 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 107 too vague, 2 failed (retried on the next start)
- Last 600 advisories Savant decided: 23% needed a new entry; Snap's confident matches agreed with Savant 96% of the time (n=123)
- Savant tokens: 248.1M in, 13.2M out ($31.41 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-09T09:44:19+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (174): Request parameter reflected into HTML without context-aware encoding
- M017 (127): Object reference not checked against the caller (IDOR)
- M019 (122): Attacker data reaches an interpreter
- N00001 (107): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (91): State-changing action authorized only by ambient session credential
- N00309 (61): Dangling delegation to an unclaimed third-party namespace
- N00223 (58): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (51): Privileged endpoint omits caller permission check
- N00074 (44): Persisted configuration label rendered as live HTML
- M018 (40): Server fetches an attacker-influenced URL (SSRF)
- N00293 (36): Unbounded online credential guessing
- N00363 (36): Request parameter interpolated into executable script context
- N00205 (35): Open redirect through an unvalidated destination parameter
- N00227 (35): Untrusted URL emitted as link target without scheme restriction
- N00335 (34): Stored author content rendered unescaped in an administrative listing
- N00018 (32): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00312 (31): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00034 (27): Special key in dynamic assignment reaches prototype accessor
- N00260 (27): Stored XSS through unescaped uploaded file or directory name
- N00366 (25): Reflected parameter text rendered as trusted page content

## Newest entries

- N01158 (under M004) **Per-transaction rounding of a proportional fee evaded by splitting**: A fee is computed as a percentage of each individual awarded amount and rounded to the currency's smallest unit before being recorded. For small enough amounts the rounded fee is zero, so an actor who repeats many micro-awards delivers the full amount to the recipient while the platform collects no fee; the percentage is only ever applied per transaction, never to the aggregate.
- N01157 (under M024) **Mutable implicit PendingIntent lets a holder redirect it with the creator's privileges**: An application wraps a base intent in a PendingIntent that it hands to another party (for example through a posted notification) and leaves the PendingIntent mutable, with a base intent that names no explicit component. Any holder of the PendingIntent can supply a fill-in intent that chooses the target package and attaches clip data. When the PendingIntent is sent, it runs with the creating application's identity and permissions, so the attacker's component receives the victim's privileges and access to its content providers.
- N01156 (under M019) **Attacker-chosen URL response auto-evaluated as script**: A client-side request helper decides how to handle a response from the response's declared media type and, for a script media type, evaluates the body as code in the page origin. The request target comes from a user-supplied field with no origin restriction, so the attacker's server chooses both the body and the declared type and the response runs with the application's session.
- N01155 (under N00871) **Free-on-failure resize leaves the caller's pointer dangling**: A resize helper frees the original allocation when it cannot grow it and returns null, instead of leaving the original pointer valid the way realloc does. The caller's error or teardown path still releases the pointer it retained, so the same block is freed twice. When the requested size comes from a remote peer, the attacker can force the resize failure on demand and trigger the double release remotely.
- N01154 (under M020) **Decoded URL used as cache key**: A shared cache derives its entry key from a percent-decoded or otherwise normalized form of the request URL instead of the raw request target. Distinct raw URLs therefore map to the same key even though they name different origins or resources, so content fetched through one encoding is served for another. An attacker poisons the entry through an attacker-reachable origin and the victim's request for the legitimate URL is answered from that entry.
- N01153 (under M004) **Signed line-item quantity reduces an aggregate total**: An order aggregate (total price, tax base, or item count) is computed from line items whose numeric quantity is parsed as a signed value and never range-checked. A negative quantity subtracts the item's price from the aggregate while the fulfillment path still treats the line as a real item, so the payer is charged less than the delivered goods are worth.
- N01152 (under M016) **Role-scoped duplicate membership survives revocation**: A principal can hold several membership records in the same container because each accepted invitation is stored under the invited role instead of under the principal. The removal path updates only the record it addresses, so the principal keeps the authority of the remaining records while the member listing shows it as gone. A session credential captured while the leftover record existed is still resolved against it and keeps authorizing state-changing calls.
- N01151 (under M003) **Concealed identifier revealed when its masking path is unavailable**: A sensitive identifier is kept from a user only because the action that needs it is routed through a service that substitutes its own address for the real one. The client still holds the identifier for the case where that service cannot be reached, and when the action fails or the device is offline, an auxiliary display path or a local record shows the raw value. The concealment therefore lives in the network-dependent path and in the client's normal rendering, not in the data the client receives.
- N01150 (under N00223) **Content isolation policy scoped by response media type**: A response security policy intended to keep attacker-supplied content inert is applied only to responses whose declared media type is HTML. The same endpoint also returns other media types that browsers execute as active documents, such as SVG served inline, so script embedded in the non-HTML document runs in the application origin even though the policy is configured. The protection is keyed to one representation instead of to whether the response can execute.
- N01149 (under M019) **Unescaped identifier concatenated into a directory-service search filter**: An authentication handler builds a directory-service search filter by concatenating a user-supplied identifier into an OR expression over several attributes without escaping the filter grammar's metacharacters. Wildcards and injected parenthesized attribute clauses change the filter's meaning, and repeating an injected presence clause makes the directory server evaluate a filter whose cost far exceeds the size of the input, so the login path can match unintended entries or exhaust server resources.
- N01148 (under M002) **Embedded NUL truncates a path at a native filesystem boundary**: A caller-controlled path or filename contains an embedded NUL byte. Application-level validation examines the whole string, but the native filesystem operation it feeds treats NUL as a terminator and acts only on the prefix. The file actually accessed is therefore not the file the validation approved, so directory, extension or name restrictions are bypassed.
- N01147 (under N00061) **Restricted-alphabet encoding of cryptographic random material**: A routine that produces keys, nonces, IVs, salts or tokens returns characters selected from a limited alphabet instead of raw random bytes. Each position carries only the alphabet's entropy, so a value whose byte length suggests a strong secret may have far fewer possible states, increasing the chance of nonce or IV reuse and weakening the cryptographic operation that consumes it.
- N01146 (under N00005) **Tokenizer delimiter set wider than rebuilt search separator**: A line from an untrusted source is split into tokens with a delimiter set that includes more whitespace characters than the single separator used to rebuild a two-token search string. The rebuilt string can match at the second token while the code advances the cursor by the first token's length plus the separator, so the cursor ends past the line's NUL terminator. An unbounded string copy from that cursor then reads the stale contents of a reused, non-zeroed buffer and returns them to the attacker.
- N01145 (under N00044) **Literal-display formatting rendered as live markup**: A rich-text formatting action that is meant to present user content literally (a code or preformatted style) is emitted into the HTML document without context-aware escaping. Markup placed in the formatted region is therefore parsed as live elements by the browser, and an event handler carried in it executes in the page origin under the viewer's session.
- N01144 (under M005) **Cross-site plantable attribution token routes a future account to the planter**: A referral or affiliate parameter is accepted on a GET request and persisted as a long-lived client cookie, so any third-party page can plant it in a visitor's browser without interaction. When the visitor later creates an account, the stored value is consumed as proof of who referred them, and the affiliate interface discloses the new account's identity, status and activity to whoever planted it.
