# Ledger build progress

Updated 2026-12-08 15:18 UTC, round 9, phase A (Savant decides every advisory).

- Advisories done: 620 of 26,295 (2.4%), 14,924 per hour this run, about 2 hours to go
- Registry: 24 starting entries + 226 new
- Outcomes: 292 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 27 too vague, 0 failed (retried on the next start)
- Last 300 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=69)
- Savant tokens: 2.6M in, 1.0M out ($0.76 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (51): Attacker data reaches an interpreter
- N00001 (37): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (19): Object reference not checked against the caller (IDOR)
- N00074 (18): Persisted configuration label rendered as live HTML
- N00018 (13): Catastrophic backtracking in pattern matching on attacker-controlled input
- M011 (11): Charged cost doesn't bound actual work
- M018 (11): Server fetches an attacker-influenced URL (SSRF)
- M007 (10): Parser differential
- N00062 (9): Privileged endpoint omits caller permission check
- M004 (8): Unbounded arithmetic reaches a special value
- M024 (8): Privileged interface reachable by untrusted callers
- N00044 (8): Request parameter reflected into HTML without context-aware encoding
- N00056 (8): Template sandbox does not isolate the host runtime
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00034 (6): Special key in dynamic assignment reaches prototype accessor
- N00050 (6): State-changing action authorized only by ambient session credential
- N00079 (6): Cyclic reference chain resolved without a visited set
- N00203 (6): Malicious package published under a name consumers install
- N00206 (6): External entity resolved from untrusted XML
- M010 (5): Degenerate input passes verification

## Newest entries

- N00226 **Brute-force lockout not re-armed when its period expires**: A lockout blocks login attempts for a fixed period. When the period ends, the protection stays disabled until a successful login re-enables it, so later failed attempts are no longer throttled or blocked.
- N00225 **Fallback authentication path taken after the configured authenticator fails**: When the configured authenticator call fails, the code falls back to a built-in check that verifies only the stored password. Extra checks the configured authenticator would enforce, such as second-factor, directory, or custom backend checks, are skipped on the fallback path, so a user with valid credentials gets in without them.
- N00224 **Request injected into a session during login completion (session fixation)**: The login flow does not correctly relate the authentication requirement to the session, so a request sent while the login form is being completed is injected into the session the victim then authenticates into. This is a session-fixation pattern in which the attacker places a request into a session the victim will use.
- N00223 (under M016) **Protection applied on one entry point to an operation but missing on a sibling entry point**: The same privileged operation or sensitive output can be reached through two or more entry points, such as alternate authentication mechanisms, command routes, or output modes. An authorization check, server guard, or redaction is implemented on only some of them, so the sibling path performs the effect without the protection.
- N00222 (under M015) **Authenticated encryption without key commitment opens under a second key**: The authenticated encryption scheme does not commit to its key, so one ciphertext can be built that validates under a second key while the stored identifiers and version stay the same.
- N00221 (under M024) **Login issues a credential with more privilege than the user's role**: At login, the credential issued to a user, such as an API key, is built from a broader privilege set than the user's role. Administrative endpoints then accept that credential, so their checks pass for a low-privilege user.
- N00220 (under M011) **Unhandled error on a file-serving route logs a full traceback per request**: A route that needs no authentication maps a caller-chosen sub-path to a file-serving response. The existence check accepts directories, so the request reaches a response step that raises an error, and the framework writes a full traceback to the log for every such request. Cheap requests therefore produce large log volume that the request cost does not reflect.
- N00219 (under M011) **Arbitrary-precision parse of an attacker-sized numeric field**: A parser converts an attacker-supplied numeric field into an arbitrary-precision decimal without a limit on its digit count or exponent. Conversion and later arithmetic cost grows superlinearly with the number of digits, so a short field with a very long fraction or a huge exponent keeps the processor busy for a long time.
- N00218 (under M011) **Repeated match calls rescan the input from its start**: An iterative matching API (find in a loop, match-all, split, replace-all) restarts the scan at offset zero for every match when a pattern feature or mode disables the early exit. Each call walks the whole input again, so k matches over n characters cost about k times n work, which is quadratic when matches are dense.
- N00217 **Encryption key is a constant or derived directly from a password**: Sensitive data is encrypted with a key that is fixed in the program or computed directly from a user-chosen password, without a random key or a proper key-derivation step. The key carries far less entropy than its length suggests, so anyone who learns the constant, or guesses the password, can derive the key and decrypt the stored or transmitted data.
- N00216 **Pushback moves the read position past the end of the buffered data**: A pushback (unread) operation on a buffered stream that is backed by a string or byte buffer does not keep the read position and the pushed-back length inside the data. A later read returns bytes beyond the logical end of the data, which can be memory outside the buffer.
- N00215 (under M019) **Framing character in attacker value splits an output record**: An untrusted value that contains a framing character of the output format (a carriage return or line feed in a header or log line, or the terminator byte of a NUL-terminated name) is written without neutralizing that character. The consumer treats the character as a record boundary, so the rest of the value is read as a new header, log record or field that the application did not intend to emit.
- N00214 (under M019) **Argument list flattened into one command-line string**: A process launcher joins its target and argument list into one command-line string that the operating system splits again into arguments. A double quote in the target or in an argument closes the quoting the launcher added, so the text after it becomes a separate argument, and the caller can insert arguments the launcher did not intend.
- N00213 (under M019) **Privileged service executes commands from a user-writable configuration file**: A service that runs with elevated privileges reads a configuration file whose contents name commands it executes. The file, or a directory on its path, can be written by a less-privileged local account, so that account controls the commands the privileged service runs when it next starts.
- N00212 (under M016) **Element type taken from a declared attribute instead of the buffer**: An operation chooses how to read its typed input buffers from a declared element-type attribute, and does not verify that each buffer's actual element type matches it. A buffer whose actual type differs is read as the declared type, which trips an internal consistency check and aborts the process.
