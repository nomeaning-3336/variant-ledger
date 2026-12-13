# Ledger build progress

Updated 2026-12-13 17:30 UTC, round 131, phase B (Snap settles its confident matches). Imported 38 new entries from the batched Savant workers.

- Advisories done: 31,172 of 33,448 (93.2%), 0 per hour this run
- Registry: 24 starting entries + 4,949 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 12,924 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,131 too vague, 7 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1116): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (782): Request parameter reflected into HTML without context-aware encoding
- M019 (673): Attacker data reaches an interpreter
- N00223 (576): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (466): Object reference not checked against the caller (IDOR)
- N00062 (449): Privileged endpoint omits caller permission check
- N01471 (377): Persisted form fields rendered as live HTML
- N00018 (324): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (324): State-changing action authorized only by ambient session credential
- N00154 (318): Raw sensitive value copied into a secondary output
- M018 (262): Server fetches an attacker-influenced URL (SSRF)
- N00206 (255): External entity resolved from untrusted XML
- N00335 (200): Stored author content rendered unescaped in an administrative listing
- N00205 (195): Open redirect through an unvalidated destination parameter
- N00203 (194): Malicious package published under a name consumers install
- N00034 (185): Special key in dynamic assignment reaches prototype accessor
- N00010 (172): Code or resource fetched over an unauthenticated channel
- N00215 (160): Framing character in attacker value splits an output record
- N00227 (155): Untrusted URL emitted as link target without scheme restriction
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N04949 (under N00154) **Incremental-hash finalizer output mistaken for digest**: A value is hashed with an incremental digest API whose finalization call returns its argument followed by the digest of the accumulated state, and the code treats that whole return value as the digest. Secret material passed as the argument is therefore reproduced verbatim in the field that is published, so the 'hash' discloses the secret instead of committing to it.
- N04948 (under N01473) **Proxy rejection response leaves TLS unestablished**: A client asks a forward proxy to tunnel to a secure origin. When the proxy answers the tunnel request with a non-success status, the client keeps using the connection for application data without running TLS, so traffic meant to be protected crosses the network in cleartext.
- N04947 (under N02946) **Trait-declared length trusted for array initialization**: A macro or generic initializer fills a fixed-size backing array using a length constant read from a user-implementable trait, without verifying that the constant equals the array's actual length. A manual implementation that declares a smaller length leaves trailing elements uninitialized while the container still exposes them as live values, so later safe access reads uninitialized memory as valid elements.
- N04946 **Security cookie prefix misspelled in default name**: A cookie that carries a security-relevant value is named with a misspelled form of a reserved cookie-name prefix, so the user agent does not apply the constraints that prefix enforces (secure transport, no Domain attribute, and a fixed Path). The cookie can therefore be set or overwritten from an insecure context or a sibling host, and the origin guarantee that the prefix is meant to provide is silently absent.
- N04945 (under M011) **Declared virtual size trusted for backing storage**: A sparse disk image declares a virtual size far larger than the data it actually stores. The consumer provisions, copies or converts storage from that declaration without checking it against the delivered content or a quota, so a small crafted image consumes host disk.
- N04944 (under N00163) **Port-scoped network deny bypassed by redirect target**: A capability policy denies outbound access to a host and port, but when an allowed URL redirects, the redirect target is represented without its port. The port-scoped deny rule therefore no longer matches and the redirect is followed to the denied destination.
- N04943 **Password hashing work factor too low**: The default password hashing algorithm is configured with a work factor low enough that stored password hashes can be cracked quickly. Because the cost per guess is small, an attacker who obtains hashes recovers passwords far faster than the algorithm's name suggests.
- N04942 (under M019) **Database query result passed to dynamic code evaluation**: A database query is assembled from untrusted input and executed, and the value it returns is handed to the host language's dynamic evaluation primitive. The injection lets the attacker choose the evaluated text, so a data-read primitive becomes code execution in the service process.
- N04941 (under N01033) **Numeric text conversion overruns fixed stack buffer**: A numeric parser converts attacker-supplied text into a fixed-width numeric value using fixed-size stack storage for digits or exponent, but does not bound the consumed text against that storage. A long numeric literal overruns the stack buffer before the value is rejected.
- N04940 (under M008) **Delegated sub-agent inherits unapproved execution defaults**: Approving creation of a delegated task authorizes only the visible prompt, but the spawned worker is constructed with permissive defaults that enable shell execution and suppress further approvals. Untrusted instructions in the workspace then drive commands the approver never saw or granted.
- N04939 (under N02309) **Forgeable in-band unquote marker in generated code**: A code generator embeds intended dynamic expressions in serialized data behind a reserved in-band marker and later replaces marker-delimited spans with raw source. Values from untrusted input are serialized into the same data without escaping the marker, so an attacker can supply it and have arbitrary text unquoted into an executable position.
- N04938 **Response integrity attribute not verified**: An authentication client accepts a server response without verifying the in-band message-authenticator attribute that binds the response to the shared secret. An attacker who can intercept or modify the response can therefore change a rejection into an acceptance while the client treats it as authentic.
- N04937 **Trust flag set from unverified credential presence**: A request-processing layer marks a request as an authenticated API request from the mere presence of credential-bearing headers, and that marker makes the cross-site-request-forgery check return success before the credential is verified. The later signature verification cannot undo the decision, so an unauthenticated caller who supplies arbitrary header values is treated as a trusted API client.
- N04936 (under M007) **Strict container type check bypassed by array-like value**: A security guard validates an attacker-supplied value by requiring a specific container type, while the component that later evaluates the value accepts any array-like object and iterates its indexed elements. An object carrying numeric keys and a length property therefore reaches evaluation without the guard's per-element checks, so the guarded policy can be tested element by element through an observable side effect.
- N04935 **Identity attribute assigned from a sibling account field**: An account-record update path derives one security-relevant identity attribute (the primary group identifier) from a different attribute of the same account (the user identifier) instead of from its authoritative source. Group-based authorization and file ownership then use the incorrect value, so the account and the files it creates receive access intended for another group.
