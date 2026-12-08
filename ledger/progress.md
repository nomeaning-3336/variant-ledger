# Ledger build progress

Updated 2026-12-08 15:16 UTC, round 7, phase A (Savant decides every advisory).

- Advisories done: 420 of 26,295 (1.6%), 886 per hour this run, about 29 hours to go
- Registry: 24 starting entries + 197 new
- Outcomes: 292 decided by Savant, 0 settled by Snap, 112 decided by Claude Haiku, 16 too vague, 0 failed (retried on the next start)
- Last 300 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=69)
- Savant tokens: 2.6M in, 1.0M out ($0.76 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (38): Attacker data reaches an interpreter
- N00001 (25): Unnormalized user-controlled path component reaches a filesystem operation
- M011 (11): Charged cost doesn't bound actual work
- M017 (10): Object reference not checked against the caller (IDOR)
- M018 (9): Server fetches an attacker-influenced URL (SSRF)
- N00074 (9): Persisted configuration label rendered as live HTML
- N00018 (8): Catastrophic backtracking in pattern matching on attacker-controlled input
- M024 (6): Privileged interface reachable by untrusted callers
- N00024 (6): Compromised publisher identity ships code under a trusted name
- N00044 (6): Request parameter reflected into HTML without context-aware encoding
- N00062 (6): Privileged endpoint omits caller permission check
- M007 (5): Parser differential
- N00154 (5): Raw sensitive value copied into a secondary output
- N00056 (4): Template sandbox does not isolate the host runtime
- N00079 (4): Cyclic reference chain resolved without a visited set
- N00083 (4): Symlink entry redirects a later same-path file write
- N00091 (4): Eager allocation from peer-declared length prefix
- N00160 (4): Line break in a value written into a line-oriented command stream
- N00162 (4): SSRF deny-list misses other spellings of a blocked address
- M021 (3): Identifier validated by prefix or substring

## Newest entries

- N00197 (under M016) **Scalar input shadows same-named upload in the validation view**: A request aggregate merges scalar parameters and uploaded files into one key space, and an empty scalar value takes precedence over a file with the same name. Validation runs against that aggregate, so optional, type and size rules for the upload pass vacuously on the empty value, while the handler later reads the file through a file-specific accessor and stores or processes it unvalidated.
- N00196 (under M011) **Aggregate coverage limit doesn't bound overlapping item count**: A parser splits an attacker-supplied list into many items and validates only their aggregate coverage or size, so overlapping or duplicate items keep the aggregate within the allowed limit while the number of items is unbounded. Each item then triggers fixed per-item work such as response part generation, seeks, reads and temporary allocations, so a small input causes work and output disproportionate to its size.
- N00195 **Auth bootstrap failure leaves privileged routes unauthenticated**: A service with no explicitly configured credentials tries to obtain them during startup. When that bootstrap step raises an error, the error is not treated as fatal: startup continues and the privileged routes are served with no authentication. The effective security therefore depends on an error path that fails open instead of closed.
- N00194 (under M018) **Read-only method wildcard admits side-effecting getter**: A management interface authorizes calls per object with method-name patterns, so a role intended to be read-only is granted every method whose name begins with a read prefix such as get. One such getter performs an outbound request to a caller-supplied URL and registers the fetched object in a global registry, so the read grant yields a server-side request primitive plus a state mutation the role cannot otherwise invoke.
- N00193 **Verification key taken from the signed document**: A signature verifier passes a signed document to a verification backend without constraining which key types may be used, and the backend's default policy accepts key material carried inside the document itself. An attacker who can alter the document replaces the signature and embeds their own key (raw key, symmetric key, or self-signed certificate), so the signature validates against the attacker's key while the application believes it was checked against the trusted issuer certificate.
- N00192 **Variable-latency arithmetic instruction on secret-derived operand**: A signing routine performs an arithmetic operation with a hardware integer division whose dividend is derived from secret key material. The instruction's execution latency depends on the operand values, so an observer who times signing operations learns information about the secret key. The remediation replaces the division with a constant-time reduction using a precomputed multiplier.
- N00191 (under M007) **CORS-safelisted content type parsed as JSON**: A server-side body parser applies JSON handling to a request whose declared Content-Type is a CORS-safelisted type (text/plain, application/x-www-form-urlencoded, multipart/form-data) instead of rejecting or parsing it as declared. Browsers send those types cross-origin with credentials and no preflight, so a third-party page can submit a well-formed JSON operation that the server executes with the victim's ambient session.
- N00190 **Padding oracle from distinguishable decryption failures**: A public-key decryption path behaves observably differently depending on whether the encoded padding is invalid, whether the padding is valid but the recovered inner key is malformed, or whether the inner key is valid. An attacker submits modified ciphertexts and uses those differences as an oracle to recover plaintext or to forge signatures with the affected key. A correct implementation would make the failure cases indistinguishable.
- N00189 **Unvalidated code lengths overflow fixed-size decode tables**: A decompressor builds Huffman-style decode tables from per-symbol bit lengths read directly out of the attacker's compressed stream. The lengths are used as indices into fixed-size count and offset arrays without being range-checked against the maximum supported length, so a value above that maximum writes past the end of the stack-allocated table.
- N00188 **Security policy change leaves established sessions authorized**: A security setting that starts requiring authentication is applied only to new requests or connections. Long-lived sessions established while authentication was disabled remain authorized, so their holder keeps read-write access after the policy changes. The system does not invalidate or revalidate all existing sessions when the authentication requirement is enabled.
- N00187 (under M004) **Zero dimension from unvalidated shape used as divisor**: A native operator reads an attacker-supplied shape argument without validating its values and then divides by a dimension taken from that shape. When the dimension is zero, the integer division raises a hardware arithmetic exception (SIGFPE) that aborts the process instead of surfacing as an ordinary input error.
- N00186 (under N00044) **Echoed request body served without type isolation is sniffed as HTML**: A handler echoes attacker-controlled request body bytes into the response without an explicit Content-Type or an X-Content-Type-Options: nosniff header. The response is therefore classified as HTML by server-side media-type detection or by the browser's MIME sniffing, so markup and script in the body are parsed as a live document in the application origin.
- N00185 **Unchecked nil payload in message forwarding**: A node accepts an attacker-supplied message and forwards it to a leader, dereferencing the message payload without checking that it is non-nil. A message whose payload is nil therefore causes a null pointer dereference that crashes the node.
- N00184 (under M016) **Default-function dispatch bypasses mutability guard**: A compiler emits the value-transfer guard for a nonpayable function inside the selector-dispatch block. Calldata shorter than a selector skips that block and enters the default function directly, so a default function declared nonpayable can receive value.
- N00183 **Token issuance skips disabled-account check**: An authentication path verifies the caller's credentials and mints a session token, but never consults the account's enabled/disabled state. Administratively disabling an account therefore does not revoke access, because the disabled user can still authenticate through this path and receive a token that the rest of the system accepts.
