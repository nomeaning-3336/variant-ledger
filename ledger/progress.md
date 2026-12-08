# Ledger build progress

Updated 2026-12-08 16:41 UTC, round 13, phase A (Savant decides every advisory).

- Advisories done: 820 of 33,404 (2.5%), 272 per hour this run, about 120 hours to go
- Registry: 24 starting entries + 317 new
- Outcomes: 487 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 32 too vague, 0 failed (retried on the next start)
- Last 500 advisories Savant decided: 55% needed a new entry; Snap's confident matches agreed with Savant 85% of the time (n=127)
- Savant tokens: 7.8M in, 1.7M out ($1.62 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (54): Attacker data reaches an interpreter
- N00001 (43): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (27): Object reference not checked against the caller (IDOR)
- N00044 (22): Request parameter reflected into HTML without context-aware encoding
- N00074 (21): Persisted configuration label rendered as live HTML
- N00018 (15): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (14): Server fetches an attacker-influenced URL (SSRF)
- M011 (11): Charged cost doesn't bound actual work
- N00062 (11): Privileged endpoint omits caller permission check
- M007 (10): Parser differential
- M024 (10): Privileged interface reachable by untrusted callers
- N00050 (9): State-changing action authorized only by ambient session credential
- M004 (8): Unbounded arithmetic reaches a special value
- N00056 (8): Template sandbox does not isolate the host runtime
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00034 (7): Special key in dynamic assignment reaches prototype accessor
- N00206 (7): External entity resolved from untrusted XML
- M021 (6): Identifier validated by prefix or substring
- N00010 (6): Code or resource fetched over an unauthenticated channel
- N00079 (6): Cyclic reference chain resolved without a visited set

## Newest entries

- N00317 (under M002) **Reserved relative path segment accepted as a name**: A name validator accepts an identifier made only of dot characters (`.` or `..`) because it treats them as ordinary name characters. The identifier is later interpolated verbatim as a segment of a URL or filesystem path, where the consuming layer resolves dot segments as relative directory references. The object's canonical route then normalizes to a different location, so the object cannot be addressed at its own path.
- N00316 (under M018) **Upload type validated by declared name while a richer format is parsed and resolves external references**: An upload handler validates the file type from the client-supplied name or extension, but the processing pipeline dispatches on the declared media type or the actual bytes and invokes a parser for a different format. That format can reference external resources, and the parser resolves those references over the network while processing the upload, so attacker-supplied file content drives server-side requests to arbitrary destinations.
- N00315 **Permissive SPF qualifier leaves a mail domain spoofable**: A domain's SPF policy ends in a permissive qualifier (softfail ~all, neutral ?all) or is absent, so receiving mail servers are told to accept mail from hosts the domain never authorized and merely mark it. An attacker can send mail claiming addresses at the domain, for example a security address, and a victim who trusts that address follows the attacker's instructions. A strict qualifier (-all) makes receivers reject such mail.
- N00314 (under N00125) **Credential committed in cleartext to a public repository**: A long-lived credential for an external service is written as literal text into a build or CI configuration file that is committed to a publicly readable source repository, instead of being supplied through an encrypted secret store. Anyone who can read the repository, including its history, obtains the credential and can act as the service account, controlling it and reading its communications. Deleting the file from the current tree does not revoke it, because earlier commits retain the value.
- N00313 (under M004) **Unchecked negative length from peer widens to a huge size at a narrowing call boundary**: A length parsed from attacker-supplied protocol data is held in a signed wider integer and never checked for negativity. A clamp meant to bound it to a fixed buffer size leaves negatives unchanged, since any negative value compares smaller than the size. When the value crosses a function boundary it is narrowed to a signed int and then converted to the unsigned size argument of a read or copy, so the receiver moves far more bytes than the buffer holds.
- N00312 (under M024) **Sensitive service reachable from untrusted networks with anonymous access enabled**: A service that stores sensitive material (source code, issue trackers, build metadata, credentials) is deployed on an address reachable from untrusted networks while authentication is disabled or anonymous access is permitted. Any client that can connect browses the stored data without credentials, so the exposure is a deployment/authentication configuration rather than a flaw in the service's code.
- N00311 (under M016) **Signature verification and launch resolved through a swappable path**: A privileged launcher verifies an executable's signature through a filesystem path and later launches that same path. The path can be a symbolic link retargeted between verification and launch, so the file that passed the signature check is not the file that executes with privilege.
- N00310 (under M009) **Validation before variable expansion**: A security check validates a configuration value in its literal form, but the value is later expanded from an environment variable before being used to build a filesystem path. The expanded value contains traversal segments, so the validated-but-rewritten value escapes the intended directory.
- N00309 **Dangling delegation to an unclaimed third-party namespace**: A DNS record for a hostname under the victim's domain delegates that name to an external service provider, but the corresponding resource at the provider was never claimed or has been released. Because the provider hands out names on a first-come basis, anyone who registers that name there serves attacker content under the victim's hostname.
- N00308 (under N00044) **Exception text reflected unescaped into HTML error page**: A handler parses an attacker-controlled request value and throws when parsing fails, and the exception message embeds the raw value. The framework's error page escapes its summary reason field but renders the exception's stack trace, which repeats the message, as HTML without escaping, so markup carried in the value becomes live content in the victim's browser.
- N00307 **Hardening policy re-permits the capability it was meant to remove**: A response is sent with a security policy meant to restrict where executable script may come from, but the policy's own allowlist contains an exception keyword that re-enables the unrestricted form (inline script, and often dynamic evaluation). Consumers honor the exception, so the control is present and looks configured while imposing no restriction, and any independent injection point in the protected document then yields script execution the policy was expected to stop.
- N00306 **Default server metadata advertises platform, version and enabled methods**: The web server answers requests with platform-generated headers that name the server software, its version and the application framework, and the OPTIONS response advertises every HTTP method the server accepts, including diagnostic ones. Because this metadata comes from the server itself rather than from any application route, it discloses the exact stack and version even on paths with no content. An attacker uses the fingerprint to select version-specific exploits and to identify diagnostic methods that may be live.
- N00305 (under M016) **Pending offer exposes counterparty contact and location**: An actor submits an offer on another party's request, and the server creates an offer object that references that request. The offer-status endpoint authorizes the caller through the offer it owns but returns fields of the underlying request, such as the counterparty's phone number and coordinates, without checking that the offer has been accepted. The bidder therefore obtains contact and location data for a request it has not been awarded.
- N00304 (under M019) **Cached executable URL trusted without origin validation**: A privileged client component loads executable content from a URL held in a shared, domain-scoped persistent store instead of validating that URL's origin. An attacker-controlled request parameter lets content run in the same security domain and write that store, so the malicious URL outlives the request and is executed whenever the component later initializes.
- N00303 **Ignored failure return leaves output buffer uninitialized**: A serialization or encoding routine writes an object into a caller-provided buffer through a pointer and returns a length, or a negative value when its internal allocation fails. Callers discard the return value and consume the buffer anyway, so on failure they hash, compare, log or publish whatever the buffer held before the call (uninitialized stack memory, stale data, or zeros), disclosing memory contents and corrupting identity values derived from the object.
