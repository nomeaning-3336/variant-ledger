# Ledger build progress

Updated 2026-12-08 19:15 UTC, round 17, phase A (Savant decides every advisory). Stopped: STOP file found.

- Advisories done: 1,070 of 33,404 (3.2%), 185 per hour this run, about 174 hours to go
- Registry: 24 starting entries + 407 new
- Outcomes: 728 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 41 too vague, 0 failed (retried on the next start)
- Last 600 advisories Savant decided: 46% needed a new entry; Snap's confident matches agreed with Savant 86% of the time (n=160)
- Savant tokens: 16.3M in, 2.5M out ($2.89 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (56): Attacker data reaches an interpreter
- N00001 (48): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (36): Object reference not checked against the caller (IDOR)
- N00044 (35): Request parameter reflected into HTML without context-aware encoding
- N00074 (23): Persisted configuration label rendered as live HTML
- M018 (20): Server fetches an attacker-influenced URL (SSRF)
- N00050 (18): State-changing action authorized only by ambient session credential
- N00018 (16): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00062 (15): Privileged endpoint omits caller permission check
- M011 (12): Charged cost doesn't bound actual work
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- N00056 (9): Template sandbox does not isolate the host runtime
- N00223 (9): Protection applied on one entry point to an operation but missing on a sibling entry point
- M003 (8): Invariant enforced only by the honest client
- M004 (8): Unbounded arithmetic reaches a special value
- M021 (8): Identifier validated by prefix or substring
- N00034 (8): Special key in dynamic assignment reaches prototype accessor
- N00205 (8): Open redirect through an unvalidated destination parameter
- M020 (7): Cache key omits an input that changes the response

## Newest entries

- N00407 (under N00210) **Script-capable upload format outside the content filter's model**: An upload or attachment filter classifies dangerous content as the text formats it knows (markup and script) and therefore accepts a stored file in another format that the browser executes as active content. The file is served inline from the application origin with that active media type, so script embedded in the file, or supplied to it through a parameter it interprets, runs in the origin with the viewer's session. The filter's model of executable content is narrower than the serving stack's.
- N00406 **Unverified unique-identifier claim outlives the claimant**: Account creation enforces uniqueness on an identifier such as an email address against whoever presents it first, before any proof that the presenter controls it. Changing the identifier on the account afterwards does not release the previously recorded value, so the identifier's real owner is refused registration while the account holding the stale reservation stays fully usable without ever having verified an address.
- N00405 (under N00207) **Captured state-changing request replays after access revocation**: Access to a resource is granted through membership in a private group, and removing a member updates the membership list without invalidating the authenticated requests that member captured earlier. The state-changing endpoint still executes the replayed request, so the authorization it relies on comes from the session and the supplied resource identifier rather than from the caller's current membership. The removed user loses the ability to view the resource but keeps the ability to mutate it.
- N00404 (under N00306) **Authentication challenge discloses internal host identity**: A web endpoint has an integrated challenge-response authentication scheme enabled. An unauthenticated client sends a negotiation message, and the server answers with a challenge whose target-information fields encode the host's NetBIOS and DNS computer names, domain and forest names, operating system version, and a timestamp. The challenge is produced before any credential is verified, so anyone who can reach the endpoint learns the internal identity and platform of the server.
- N00403 (under N00309) **Dangling address record to reclaimable network address**: A DNS record for a hostname under the victim's domain still points to a network address whose backing resource was deleted, so the address is no longer controlled by the victim. The hosting provider may reassign that address to another account, and whoever obtains it receives the hostname's traffic and can serve content or obtain certificates for it. The delegation is dangling because the DNS name remains live while the resource it references is unclaimed.
- N00402 (under M017) **Predictable action link from a shared constant plus a counter**: A security-sensitive one-click action (overriding a warning, disabling a protection) is authorized solely by a link whose identifier is a globally constant value followed by a monotonically increasing counter, and the prompt carrying that link is served in the origin of the site it warns about. That site can read one valid link from its own warning, predict every later link, and trigger actions for other hosts or protection features without the user's knowledge. The identifier is not bound to the warned host, the prompt instance, or the user who was supposed to confirm it.
- N00401 (under M007) **Encoded cookie name spoofs a security prefix**: A server-side cookie parser URL-decodes cookie names, while the browser enforces reserved cookie-name prefix restrictions on the raw, undecoded name. An attacker uses percent-encoding in the raw name to avoid the browser's prefix restrictions, and the parser decodes it into a name carrying a security prefix that the application trusts. The application's security decision therefore rests on a cookie name that was neither validated nor integrity-protected against spoofing.
- N00400 **Quantized value recovered at flip boundaries**: A sensitive numeric value is rounded or floored server-side before it is returned to the client as a privacy mitigation. Because the quantization is deterministic and monotone in the true value, an attacker who can vary an input that changes the true value can locate the input at which the returned quantum flips and bisect it to arbitrary precision. Repeating this from several independent positions recovers exact distances that are then combined geometrically to reconstruct a hidden location.
- N00399 **Transport-security policy header absent**: A web application serves responses without a Strict-Transport-Security policy header, so browsers receive no instruction to require HTTPS for the origin on later requests. An initial or subsequent plaintext request therefore stays usable, and an on-path eavesdropper can read or modify the traffic.
- N00398 (under N00001) **Request-derived path passed to a dynamic module loader**: A server resolves a handler or controller by joining a base directory with a request-derived path component and then loads the result with a dynamic module loader. The path is neither normalized nor confined to the base, so dot segments in the request walk out of the intended directory and an arbitrary file on the host is loaded and executed as code with the server's privileges.
- N00397 **One-time reset credential delivered over unencrypted mail transport**: A password-reset (or similar one-time) bearer credential is delivered by email over a transport hop that does not use TLS, so the message and its reset link are readable by an on-path observer. Because the link alone is sufficient to change the account credential, reading the mail yields account takeover.
- N00396 (under M007) **Regex tag rewrite re-emits attribute captures unescaped**: A tag-rewriting step locates image tags with a regular expression and rebuilds each tag by concatenating captured groups into a format string. The regex's notion of where the src value ends diverges from the browser's tokenizer when the tag contains spaces or mixed single and double quotes, so attacker-controlled text lands in the rebuilt tag outside the intended attribute. The browser parses that text as additional attributes such as event handlers, and because the content is persisted, the script executes for higher-privileged viewers.
- N00395 **Peer-driven graceful close on an error path leaks connection resources**: An error path rejects a connection by writing a diagnostic and performing a graceful close that completes only when the peer reads the diagnostic or closes its side. The peer is untrusted and can withhold any response, so each rejected connection keeps its socket, associated buffers and file descriptor alive indefinitely. Repeated connections exhaust the process's file-descriptor limit and memory, and nothing is reclaimed because no bounded timer forces the socket to be destroyed.
- N00394 (under M008) **Repeated request parameter resolved differently by prompt and action**: A confirmation or intent page derives the identity it presents to the user from one occurrence of a request parameter, while the action executed on approval resolves the same parameter name (or a companion identifier parameter) to a different occurrence. The user approves one target and the request acts on another.
- N00393 (under M002) **NUL character accepted in a persisted name field**: A user-controlled name field is persisted without rejecting the NUL character, so a request edited outside the UI stores a value the interface never produces. Consumers that handle the stored name as a NUL-terminated string see only the prefix before the NUL, so the effective identity can diverge from the stored or displayed one.
