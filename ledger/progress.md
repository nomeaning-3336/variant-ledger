# Ledger build progress

Updated 2026-12-09 15:38 UTC, round 38, phase B (Snap settles its confident matches).

- Advisories done: 5,018 of 33,448 (15.0%), 215 per hour this run, about 132 hours to go
- Registry: 24 starting entries + 1,361 new
- Outcomes: 4,419 decided by Savant, 163 settled by Snap, 301 decided by Claude Haiku, 135 too vague, 10 failed (retried on the next start)
- Last 600 advisories Savant decided: 26% needed a new entry; Snap's confident matches agreed with Savant 100% of the time (n=9)
- Savant tokens: 350.1M in, 16.1M out ($43.07 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- N00044 (216): Request parameter reflected into HTML without context-aware encoding
- M017 (147): Object reference not checked against the caller (IDOR)
- M019 (143): Attacker data reaches an interpreter
- N00001 (119): Unnormalized user-controlled path component reaches a filesystem operation
- N00050 (103): State-changing action authorized only by ambient session credential
- N00309 (80): Dangling delegation to an unclaimed third-party namespace
- N00223 (66): Protection applied on one entry point to an operation but missing on a sibling entry point
- N00062 (65): Privileged endpoint omits caller permission check
- N00335 (50): Stored author content rendered unescaped in an administrative listing
- N00074 (49): Persisted configuration label rendered as live HTML
- M018 (48): Server fetches an attacker-influenced URL (SSRF)
- N00312 (46): Sensitive service reachable from untrusted networks with anonymous access enabled
- N00363 (46): Request parameter interpolated into executable script context
- N00227 (44): Untrusted URL emitted as link target without scheme restriction
- N00260 (41): Stored XSS through unescaped uploaded file or directory name
- N00293 (41): Unbounded online credential guessing
- N00205 (40): Open redirect through an unvalidated destination parameter
- N00547 (38): Persisted account setting rendered unescaped by a second surface
- N00018 (34): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00034 (34): Special key in dynamic assignment reaches prototype accessor

## Newest entries

- N01361 (under N00154) **Second-factor shared secret returned by a factor-management response**: An endpoint that manages a second factor (for example renewing or revoking it) returns the shared secret used to generate one-time codes in its response. The secret is meant to remain inside the authenticator device, so a party holding only an authenticated session can enroll it in an authenticator application and produce valid codes for checks that are supposed to prove possession of the second factor.
- N01360 (under M008) **Approval prompt degrades to generic view for input the executor accepts**: A signing prompt decodes the requested action with a strict decoder, while the execution layer accepts a non-canonical encoding of the same action by zero-padding the missing bytes. When the decoder fails on the short input, the prompt falls back to a generic description instead of refusing, so the user approves a transfer or approval without seeing its recipient, amount or asset.
- N01359 (under M016) **Terminal input injection escapes a sandbox**: A sandbox that confines filesystem writes still permits the confined process to write to the controlling terminal device. That device supports an ioctl which inserts bytes into the terminal's input queue as if the user had typed them, so the confined process queues a command line that the user's unsandboxed shell executes once the sandboxed job exits. The sandbox policy checks the write target (the terminal path) as harmless, while the security-relevant effect happens in a different object: the shell's pending input, outside the sandbox.
- N01358 (under M004) **Unbounded color index into palette channel arrays**: An image-processing entry point accepts a caller-supplied integer color and rejects only negative values. For images represented by a palette with fixed-size per-channel arrays, the color is used directly as an index into those arrays during color matching, so values beyond the palette maximum read outside the arrays and can return adjacent memory contents.
- N01357 **Back-reference survives a hook's in-place conversion that frees its target**: A native deserializer reconstructs an object graph that can contain explicit back-references to values parsed earlier, and it invokes lifecycle hooks on reconstructed objects while parsing continues. A hook performs an in-place conversion of a value that is also the target of such a reference, releasing the value's contents, but the reference is left pointing at the released memory. A later use of the reference reads or writes freed memory that the attacker can reoccupy with crafted data, yielding memory disclosure or code execution.
- N01356 (under M007) **Percent-decoded authority after host allowlist check**: A URL is checked against a host allowlist by parsing it, and percent-encoded bytes are treated as ordinary host characters, so a host whose trailing text matches the allowlisted domain passes. The HTTP client then percent-decodes the entire URL, including the authority, before sending it, so the encoded separator becomes a path delimiter: the effective host becomes the attacker-chosen prefix and the allowlisted text moves into the path. The check and the connection therefore disagree about which host is contacted.
- N01355 (under N00010) **TLS peer accepted without certificate or hostname validation**: A client establishes a TLS connection to a server but never verifies the peer's certificate chain against trusted authorities or checks that the certificate names the requested host. It therefore accepts any certificate an on-path attacker presents and exchanges credentials or other sensitive data over the resulting channel, which the attacker can read or modify.
- N01354 (under N00139) **Credential-store identifier resolved as a relative file first**: A credential-loading backend receives a bare name meant to select a client certificate and key from a trusted credential store. The backend also treats that name as a relative filesystem path and resolves it against the process working directory, so a file with the same name, creatable by another local principal, is selected instead of the store item. Loading then fails and the application cannot establish an authenticated connection.
- N01353 (under M002) **Embedded NUL truncates a quoted database literal**: A value is validated in full by application code (blacklist, suffix or extension check) and only afterwards converted into a database literal by a quoting routine that treats an embedded NUL as the end of the string. The database therefore receives and executes only the prefix, which is exactly the value the validator would have rejected, so the check and the executed statement apply to different strings.
- N01352 (under N00005) **Signed offset correction rebases a parser pointer outside the validated buffer**: A parser in native code computes a base-pointer correction as a fixed header size plus an entry count times an entry size minus an offset value read from the same untrusted input, then applies that signed delta to its buffer pointer. The nearby length check bounds only the entry count against the original buffer length, so a crafted count and offset pair leaves the parser reading directory entries through a pointer outside the validated buffer.
- N01351 (under M019) **Format string compiled as executable code**: A logging or templating feature treats its format string as source code: it assembles a function body by concatenating the format string with substituted values and compiles it with a dynamic code constructor. An attacker who can influence that format string, including indirectly by polluting a property the feature reads as its default format, causes arbitrary script to execute in the process.
- N01350 (under M019) **Template source loaded from a caller-supplied URI**: A preview or rendering endpoint accepts the location of the template it will process from the request instead of using fixed server-side content. The location is resolved as a URI with the server's file and network access, so a local-file scheme with traversal reads arbitrary files and a remote scheme fetches attacker-hosted content. The retrieved content is then interpreted as a server-side template, so file inclusion becomes template injection and, where the template reaches host objects, code execution.
- N01349 (under M002) **Unset security attribute restored by content-side counter**: A renderer disables a risky extension by unsetting a configuration attribute (leaving it absent or empty) instead of locking it. The same document language offers an attribute reference with a write side effect, such as a counter given a seed that assigns that seed to the named attribute, so untrusted document text recreates the attribute after defaults are applied. The extension then consumes the recreated value as trusted configuration and reads the file or URL it names, or saves generated output to the path it names.
- N01348 **Invalid key material leaves a null key handle dereferenced by a conversion routine**: A conversion routine derives a key handle from a certificate and then uses it without checking that the certificate's key material was valid. Invalid key material makes the derivation return a null handle, and the routine dereferences it instead of rejecting the input, terminating the process.
- N01347 (under M002) **Empty allowlist restored to the default capability set**: An option language lets a caller remove entries from an allowed set, including removing every entry. After the removals the set is empty, and a later selection step interprets an empty set as 'no selection was supplied' and replaces it with the default set. The default contains capabilities the caller explicitly removed, so an explicit restriction is silently undone.
