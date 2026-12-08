# Ledger build progress

Updated 2026-12-08 17:00 UTC, round 15, phase A (Savant decides every advisory).

- Advisories done: 920 of 33,404 (2.8%), 292 per hour this run, about 111 hours to go
- Registry: 24 starting entries + 354 new
- Outcomes: 585 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 34 too vague, 0 failed (retried on the next start)
- Last 600 advisories Savant decided: 52% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=157)
- Savant tokens: 11.0M in, 2.0M out ($2.10 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (55): Attacker data reaches an interpreter
- N00001 (45): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (32): Object reference not checked against the caller (IDOR)
- N00044 (27): Request parameter reflected into HTML without context-aware encoding
- N00074 (22): Persisted configuration label rendered as live HTML
- M018 (16): Server fetches an attacker-influenced URL (SSRF)
- N00018 (16): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (12): State-changing action authorized only by ambient session credential
- N00062 (12): Privileged endpoint omits caller permission check
- M011 (11): Charged cost doesn't bound actual work
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- M004 (8): Unbounded arithmetic reaches a special value
- N00034 (8): Special key in dynamic assignment reaches prototype accessor
- N00056 (8): Template sandbox does not isolate the host runtime
- N00223 (8): Protection applied on one entry point to an operation but missing on a sibling entry point
- M003 (7): Invariant enforced only by the honest client
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00206 (7): External entity resolved from untrusted XML
- M020 (6): Cache key omits an input that changes the response

## Newest entries

- N00354 (under M024) **Deeplink path passed to a type-dispatching open API**: A client registers a custom URL-scheme handler that takes a resource path from the link and forwards it to the platform's generic 'open' API. That API dispatches on the file's type instead of the handler's intent to view it, so executable file types are launched rather than displayed. The handler neither restricts the result to safe file types nor verifies that the request originated from the client's own trusted UI.
- N00353 (under N00005) **Color conversion bounds exceed a component buffer**: A native image decoder allocates component data buffers during decoding, then a color-space conversion routine iterates over image positions using bounds shared across components and dereferences every component buffer at each position. A crafted image whose component allocation is smaller than those bounds makes the routine read past the end of that allocation, aborting the decoder process under AddressSanitizer.
- N00352 (under M020) **Connection reuse key omits a security-relevant option**: A client pools established connections and picks one for reuse using a key that leaves out an option governing the connection's authentication properties. A connection created under a laxer setting, such as broader credential delegation, is reused for a request that asked for a stricter or disabled setting, so that request runs with the earlier connection's negotiated privileges instead of its own.
- N00351 **Unchecked object construction failure dereferenced during property merge**: A deserializer reads a class name from untrusted serialized data and calls an object-initialization routine, but does not check whether it succeeded. For a class that cannot be instantiated (an interface, trait, or abstract class), the routine reports failure and leaves a null object in the output slot; the deserializer then merges properties into that null object, dereferencing it and terminating the process.
- N00350 (under M004) **Minimum length check not scaled to configured digest size**: A protocol handler authenticates a peer-supplied session ticket with a keyed hash whose digest algorithm is configurable, but validates the ticket length against a fixed minimum that assumes a short digest. With a longer digest configured, a ticket shorter than the digest yet above the minimum passes the check; subtracting the digest size from the ticket length produces a negative value that converts to a huge unsigned length when passed to the hash update. The hash routine then reads past the ticket buffer and the process crashes.
- N00349 **Destructor frees an object still queued in the collector**: A garbage collector invokes user-defined destructors while it still holds and will later process objects in its working set. A destructor releases or invalidates another object that is queued in the same collection cycle, so the collector continues to read or write memory that has been freed. Attacker-controlled object graphs that combine references or cycles with destructors trigger the sequence, allowing memory disclosure or code execution.
- N00348 (under M021) **OAuth redirect URI extended with traversal segments**: An authorization server approves a redirect_uri that is the client's registered callback with relative path segments appended, because the registered value is still matched (prefix or origin comparison) and the segments are not rejected or normalized. The user agent collapses the dot segments when following the redirect, and the authorization code appended to the URI is delivered to a different path on the same origin, where the page's analytics or logs expose it to the attacker.
- N00347 **Development build artifacts and source maps served in production**: A deployed client asset is served in its development form: unminified or uncompiled output, embedded original sources, a source map, comments, version banners or a style guide. The build step that would compile and strip these artifacts was not applied, or the development artifacts were published alongside the production bundle, so anyone who can request the asset recovers internal source structure and whatever comments or metadata the developers treated as private.
- N00346 **User-selected sender address on application-generated mail**: A feature that sends mail on a user's behalf takes the sender address from request input and passes it to the mail transport instead of using the application's configured address or the authenticated user's own address. The message is delivered through the application's mail infrastructure, so the recipient attributes it to whatever address the attacker typed, enabling impersonation and phishing.
- N00345 (under M012) **Temporary sibling name exceeds filesystem component limit**: A state file is updated by writing a temporary sibling whose name is the supplied path plus a fixed-length suffix and extension, without checking the final component against the filesystem's maximum name length. When the supplied component is already near that limit, temporary file creation fails, and the error or fallback path truncates or replaces the original file instead of preserving it.
- N00344 (under M011) **Fetch bounded only by a wall-clock timeout**: A server-side component fetches a URL chosen by an untrusted user and bounds the download only with a wall-clock timeout, not with a maximum byte count or storage quota. The amount transferred is the attacker's bandwidth times the timeout, so a large, fast resource fills disk and saturates bandwidth for the whole window, and each additional message repeats the fetch.
- N00343 (under M007) **Path parameter echoed in breadcrumb UI**: A navigation UI builds breadcrumb text from a caller-supplied path parameter and displays it even when the path is invalid or does not resolve, so attacker-chosen text appears in a trusted area as if it were an application message. The fallback that would replace an invalid path with the root is performed only by client-side script, and it can be suppressed by a value that makes the underlying request fail (a null byte causing a content-security error) or by pointing at a path that answers with a redirect. URL-encoded dot segments bypass traversal checks that inspect the still-encoded form, keeping the crafted value in the parameter.
- N00342 (under N00044) **Partially escaped stored URL reaches innerHTML**: Data derived from an attacker-controlled source is persisted and later rendered into a page. The escaping pass covers most fields but omits a URL-valued field, which is assigned through innerHTML, so HTML markup carried in the URL is parsed as live markup and script runs in the application origin.
- N00341 (under M024) **Unmediated device-access API in an unprivileged renderer**: An embedded browser runtime exposes a privileged device-access API to renderer content that is supposed to have no system privileges. The permission broker neither prompts nor denies the request, so the call resolves to a live device handle and untrusted content gains read/write access to nearby devices.
- N00340 (under M008) **Unguarded console paste enables self-XSS**: The application provides no self-XSS protection: a browser surface that executes user-pasted JavaScript (such as the developer console) accepts attacker-supplied code without a blocking warning or explicit confirmation. A user who is tricked into pasting the code runs it in the page's origin with their own session, so the attacker needs only a communication channel to the victim, not any access to the application.
