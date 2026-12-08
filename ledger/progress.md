# Ledger build progress

Updated 2026-12-08 16:19 UTC, round 11, phase A (Savant decides every advisory). Stopped: STOP file found.

- Advisories done: 720 of 26,295 (2.7%), 206 per hour this run, about 124 hours to go
- Registry: 24 starting entries + 281 new
- Outcomes: 389 decided by Savant, 0 settled by Snap, 301 decided by Claude Haiku, 30 too vague, 0 failed (retried on the next start)
- Last 400 advisories Savant decided: 60% needed a new entry; Snap's confident matches agreed with Savant 83% of the time (n=92)
- Savant tokens: 5.0M in, 1.4M out ($1.18 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (52): Attacker data reaches an interpreter
- N00001 (40): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (20): Object reference not checked against the caller (IDOR)
- N00074 (18): Persisted configuration label rendered as live HTML
- N00044 (15): Request parameter reflected into HTML without context-aware encoding
- N00018 (14): Catastrophic backtracking in pattern matching on attacker-controlled input
- M018 (12): Server fetches an attacker-influenced URL (SSRF)
- M011 (11): Charged cost doesn't bound actual work
- M007 (10): Parser differential
- N00062 (10): Privileged endpoint omits caller permission check
- M024 (9): Privileged interface reachable by untrusted callers
- M004 (8): Unbounded arithmetic reaches a special value
- N00056 (8): Template sandbox does not isolate the host runtime
- N00024 (7): Compromised publisher identity ships code under a trusted name
- N00050 (7): State-changing action authorized only by ambient session credential
- M021 (6): Identifier validated by prefix or substring
- N00010 (6): Code or resource fetched over an unauthenticated channel
- N00034 (6): Special key in dynamic assignment reaches prototype accessor
- N00079 (6): Cyclic reference chain resolved without a visited set
- N00203 (6): Malicious package published under a name consumers install

## Newest entries

- N00281 (under M002) **Reserved device name accepted in a non-final path segment**: A path sanitizer applies its reserved-device-name filtering to the whole requested path instead of to each segment. The platform filesystem still interprets a device name in any segment as that device, so a multi-segment path consisting of an ordinary directory followed by a device name passes validation, is opened successfully, and a subsequent read blocks indefinitely.
- N00280 (under M016) **Unilateral upgrade link accepted without reciprocal validation**: A client accepts a predecessor/successor link declared by one object as proof that another object has been replaced, without requiring the referenced object to confirm the same relationship or checking that the claimant is authorized to act for it. An attacker can therefore attach an unrelated object to a victim object's history and make the client hide, leave, or redirect away from the victim.
- N00279 (under M004) **Attacker-sized tensor parameters trip a fatal internal assertion**: A native operator derives internal sizes, loop bounds and allocation amounts from caller-supplied shape and distribution parameters without validating them against the ranges its own arithmetic can represent. A large shape product or an extreme parameter value violates an invariant that is enforced with a fatal CHECK/assert macro, so the whole process aborts instead of returning an input error.
- N00278 (under N00014) **Alternate case spelling of a protocol field bypasses a case-sensitive security check**: A security component matches, strips or checks a protocol field by its exact spelling, but the protocol defines field names as case-insensitive and the downstream server resolves every spelling to the same field. An attacker sends a sensitive header (identity, forwarding or authorization) in lowercase or mixed case, so the component ignores it while the origin honors it as if the trusted component had produced it.
- N00277 (under N00223) **Obfuscated response undermined by auxiliary output field**: An operation is designed to hide whether a supplied identifier exists by always returning the same success value, yet its resolver still places lookup-dependent internal state (such as a record id) in the payload for downstream resolvers. A separate, often deprecated or legacy, output field registered on the same response type resolves that internal state, so selecting it distinguishes existing from non-existing identifiers and can expose the resolved record's readable fields.
- N00276 (under M011) **Unbounded cost of converting attacker markup**: An endpoint converts attacker-authored markup to HTML with work that grows disproportionately for crafted input, and no input size cap, timeout, or cost bound applies to the conversion. A small malicious document occupies the server for a long time, and because the conversion runs synchronously, other requests are not served until it finishes.
- N00275 (under M014) **Exact-token denylist misses equivalent primitives**: A security filter blocks dangerous operations by matching a fixed list of literal function names or keywords instead of by capability. The execution layer offers the same capability under a different name (near-name variant, alias, or a grammar where the blocked keyword is optional), so the operation passes the filter while the filter's verdict is treated as authorization to execute it.
- N00274 (under M019) **Prompt-injected model output executed as privileged query**: An agent asks a language model to turn natural-language input into a statement for a privileged interpreter and executes the returned statement without restricting its type or capabilities. The model's context includes attacker-influenceable text (the request itself or data returned by earlier tool calls), so injected instructions steer the generated statement. The capabilities of the executing identity (roles or dialect features that allow host-command execution, file access, or administrative operations) then escalate statement injection to code execution or data compromise.
- N00273 **Unicode label preparation omits the bidirectional rule**: A Unicode preparation step for internationalized labels performs normalization and mapping but omits the bidirectional rule, which requires a label containing a right-to-left character to have no left-to-right characters and to start and end with a right-to-left character. When such a label sits next to a right-to-left label, the bidirectional display algorithm can place its digits or letters on the other side of the separating dot, so a host under one domain renders identically to a host under a different domain.
- N00272 (under M017) **Coarse ownership gate on a global identifier lookup**: An endpoint is reachable by any authenticated caller who owns at least one object of a protected type, and then resolves arbitrary caller-supplied identifiers (username, email) against the entire user directory, returning each matched user's full profile. No relationship between the caller and the resolved user is checked and the response is not reduced to a minimal projection, so one owned object unlocks enumeration and harvesting of every account's personal data.
- N00271 (under M011) **Count limit enforced after delimiter expansion**: A parser splits attacker-supplied input on a delimiter into a list of elements before enforcing a maximum element count. The split materializes every element as a copy, so a small input containing very many delimiters creates a transient list whose memory is far larger than the input, and the count limit rejects the input only after that allocation has already happened.
- N00270 (under M024) **Cross-side channel message executes on the privileged endpoint**: A remoting channel between a controller and its worker agents carries typed messages, and handlers are registered without binding each message to the side permitted to execute it. A message intended to run only on the agent is accepted and executed on the controller when an agent sends it, so the less-trusted side obtains controller-local state such as system property values. The fix restricts execution of that message to agents.
- N00269 (under M019) **Identifier-typed parameter spliced into query syntax**: A caller-supplied value whose schema or documentation declares it to be an identifier, an ID, or a constrained shorthand (such as a duration string) is concatenated into a query string without quoting, escaping, or parameter binding. At that position the query grammar accepts more than the declared type, so the value closes the surrounding literal, adds predicates or pipeline stages, and comments out the rest of the intended query. Restrictions that live only in the query text - field selection, row caps, time bounds - are therefore bypassed.
- N00268 (under N00154) **Stringified exception returned in client-facing error response**: An error handler converts a caught validation exception to its default string form, which embeds source file paths, line numbers, function names and environment-derived identity, and returns that text to the caller. A sanitizer removes only some sensitive patterns, such as memory addresses, so path and frame patterns survive. Unauthenticated clients therefore learn internal layout, runtime version and endpoint handler names.
- N00267 (under N00210) **Served file media type derived from attacker-controlled file name**: A file-serving endpoint computes the response Content-Type from the attacker-supplied file path or name instead of forcing a safe type, so a file whose name part ends with an active-content extension such as .html is returned as text/html. A previously uploaded file containing script is then rendered as a document in the application origin and executes in the browser of a user who opens the served URL.
