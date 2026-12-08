# Ledger build progress

Updated 2026-12-08 16:29 UTC, round 12, phase A (Savant decides every advisory).

- Advisories done: 770 of 33,404 (2.3%), 293 per hour this run, about 111 hours to go
- Registry: 24 starting entries + 301 new
- Outcomes: 437 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 32 too vague, 0 failed (retried on the next start)
- Last 450 advisories Savant decided: 58% needed a new entry; Snap's confident matches agreed with Savant 84% of the time (n=107)
- Savant tokens: 6.3M in, 1.5M out ($1.40 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (53): Attacker data reaches an interpreter
- N00001 (42): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (22): Object reference not checked against the caller (IDOR)
- N00044 (18): Request parameter reflected into HTML without context-aware encoding
- N00074 (18): Persisted configuration label rendered as live HTML
- N00018 (15): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (14): Server fetches an attacker-influenced URL (SSRF)
- M011 (11): Charged cost doesn't bound actual work
- N00062 (11): Privileged endpoint omits caller permission check
- M007 (10): Parser differential
- M024 (9): Privileged interface reachable by untrusted callers
- N00050 (9): State-changing action authorized only by ambient session credential
- M004 (8): Unbounded arithmetic reaches a special value
- N00056 (8): Template sandbox does not isolate the host runtime
- N00024 (7): Compromised publisher identity ships code under a trusted name
- M021 (6): Identifier validated by prefix or substring
- N00010 (6): Code or resource fetched over an unauthenticated channel
- N00034 (6): Special key in dynamic assignment reaches prototype accessor
- N00079 (6): Cyclic reference chain resolved without a visited set
- N00160 (6): Line break in a value written into a line-oriented command stream

## Newest entries

- N00301 (under M019) **External stylesheet loaded from an unvalidated URL parameter**: A request parameter is used directly as the href of a stylesheet link element that is appended to the document, with no origin allowlist or content validation. The browser fetches and applies attacker-authored CSS in the application's origin, giving the attacker control over page presentation (phishing, UI redressing, data exfiltration) and, in browsers that execute script from CSS, script execution as well.
- N00300 (under M002) **Trailing-dot absolute name bypasses name uniqueness check**: A name-existence check compares requested domain names as raw strings, but the naming system treats a fully qualified name ending in the root dot as the same name as the version without it. An attacker registers the trailing-dot spelling of a name already claimed by another party; because resolution and certificate issuance treat both spellings as the same host, attacker-controlled content is served on the victim's domain.
- N00299 (under M016) **Peer identity validated by recyclable process ID or uncovered runtime code**: A privileged inter-process service authenticates callers by checking the code signature of the peer process identified through a recyclable process ID or a path, rather than through an unforgeable kernel-supplied peer identity bound to the connection. The checked process can be replaced or its identifier reused before the privileged action runs, and a validly signed process can load attacker-controlled libraries at runtime, so the code that passed validation is not the code that performs the privileged operation.
- N00298 (under N00223) **Settlement rate fixed while a supply-changing subsystem stays live**: A shutdown procedure fixes the exchange rate between a liability token and a shared collateral pool, but it disables only a sibling component and leaves another subsystem able to accrue interest or mint the liability. A holder deposits into the still-live subsystem and later redeems the inflated balance at the fixed rate, so the extra liability claims collateral owed to other holders and late redeemers are diluted or cannot redeem at all.
- N00297 (under M008) **Framable page permits click redirection**: A page that exposes sensitive actions can be embedded in a frame by an arbitrary origin because it sends no framing restriction. An attacker overlays or obscures the embedded page so the victim's clicks land on the application's own controls, causing state changes the victim never intended to approve.
- N00296 **Password-equivalent gate cookie readable by script**: An access gate (such as a storefront password) is satisfied by a cookie whose value is a static digest of the gate password. The cookie is issued without the HttpOnly attribute (and without Secure), so any script running in the origin can read it. Because the value alone authenticates and is not tied to a revocable session or rotated, a stolen copy grants access to the protected resource without knowing the password.
- N00295 (under M016) **Cross-type data returned through an authorized object's relationship field**: Object-level authorization is enforced against the type the caller requests, but fields resolved on that object traverse a relationship into a different type that has its own independent permission. The caller holds only the first type's permission, yet the response includes identifiers and attributes belonging to the second type, such as an order number and a contact address carried inside an event message. A companion lookup that accepts those leaked identifiers as sufficient proof then returns the full record, which a direct query for the second type still denies.
- N00294 **Throttle enforced only on failed authentication**: An authentication endpoint evaluates its throttle or lockout inside the failure path, or clears the attempt counter once credentials verify, instead of rejecting every request while the limit is active. The caller is told that requests are blocked for a period, yet a request carrying valid credentials is still processed and succeeds. The restriction therefore never protects the account during the window it advertises.
- N00293 **Unbounded online credential guessing**: Authentication endpoints accept repeated credential attempts without rate limiting, lockout, or a challenge, so an attacker can keep guessing passwords online until one succeeds. A recovery endpoint that also distinguishes registered from unregistered accounts removes the remaining cost of finding valid usernames.
- N00292 **Default credentials on a publicly reachable service**: A deployed service keeps vendor or demo default accounts enabled and is reachable from untrusted networks, while its own pages document the default credential pairs (for example administrator/admin, user/user, kiosk/kiosk). An attacker who can reach the login authenticates with those credentials, and unauthenticated management or info endpoints often confirm the product, version and active configuration.
- N00291 (under M017) **Full shared manifest round-trip lets one participant rewrite another's entry**: A shared collection hands its complete metadata manifest to every participant, including entries that belong to other participants. The backend accepts a participant-supplied replacement manifest as authoritative without binding each entry to its creator, so one participant can alter or delete another's entry and render that participant's uploaded data undecodable.
- N00290 (under M007) **Diagnostic text rendering of a structured field parsed back as data**: A component needs a structured field's value but obtains it by parsing an ad-hoc human-readable rendering produced for diagnostics instead of reading the structure itself. The rendering does not escape or length-delimit embedded bytes, so attacker-influenced field contents are parsed as separators or as additional entries, and interior NUL bytes silently truncate the output. The text-derived interpretation then disagrees with the true structure, and a security decision made on it (hostname matching, name-constraint checking) diverges from the check made on the real value.
- N00289 (under M019) **Untrusted string used as a printf-style format**: Attacker-controlled text is passed as the format argument of a printf-style formatter instead of as data, so specifiers such as %s, %x and %n are interpreted as conversion instructions. Because the variadic argument list does not hold the types the attacker's specifiers request, the formatter consumes whatever values are present in registers or on the stack. A %n conversion stores the number of bytes produced so far at an address taken from that list, turning a plain string into out-of-bounds reads, a crash, or a controlled write.
- N00288 **Login credentials accepted over plaintext HTTP without server-side transport enforcement**: The sign-in form and session endpoint are reachable over plain HTTP, and the server neither redirects to HTTPS nor rejects the plaintext request, so the username and password are transmitted in the clear. The session cookie carries a Secure flag, but that only stops the browser from resending it: the server still issues it over HTTP, so a network attacker sees both the credentials and the cookie value in the response headers.
- N00287 **Rate limit keyed on an attacker-rotatable identity**: A control against brute force or notification flooding counts requests per network identity (the source address) instead of per the principal being protected. The attacker rotates that identity through proxies, VPNs, cloud addresses or a large IPv6 prefix, so attempts against one account are spread across many counters and none ever reaches its limit. The limit then bounds requests per address rather than work against the account, leaving the protected principal effectively unlimited.
