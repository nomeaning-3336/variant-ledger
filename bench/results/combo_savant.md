# Snap + Savant vs Savant alone (100 cases)

Cost counts Savant only: SubQ lists Snap 1.3 as free. Model time adds up each call's latency (Snap's calls take a fraction of a second; Savant's take several seconds).

Savant's cost is at SubQ's list price ($0.10 input, $0.50 output per 1M tokens, reasoning billed as output); SubQ lists it as free while it is in preview.

## All 100 cases

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Savant calls | Savant cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Savant writes | 91/100 | 61/64 | 30/36 | 1 | 6 | 2 | 28/100 | $0.0363 | 982s |
| A+: Savant may overrule Snap's "new" | 90/100 | 60/64 | 30/36 | 1 | 6 | 3 | 28/100 | $0.0363 | 982s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 94/100 | 60/64 | 34/36 | 2 | 2 | 2 | 45/100 | $0.0717 | 1718s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 94/100 | 60/64 | 34/36 | 2 | 2 | 2 | 55/100 | $0.0856 | 2016s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 94/100 | 60/64 | 34/36 | 2 | 2 | 2 | 59/100 | $0.0907 | 2152s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 94/100 | 60/64 | 34/36 | 2 | 2 | 2 | 60/100 | $0.0919 | 2173s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 94/100 | 60/64 | 34/36 | 2 | 2 | 2 | 65/100 | $0.0956 | 2254s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 93/100 | 59/64 | 34/36 | 3 | 2 | 2 | 67/100 | $0.0970 | 2292s |
| C: Savant alone | 93/100 | 59/64 | 34/36 | 3 | 2 | 2 | 100/100 | $0.1172 | 2795s |
| Oracle (either model right) | 97/100 | 63/64 | 34/36 | 1 | 2 | 0 | n/a | n/a | n/a |

## C01-C50 (threshold 0.85 was picked on these)

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Savant calls | Savant cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Savant writes | 45/50 | 29/31 | 16/19 | 0 | 3 | 2 | 12/50 | $0.0161 | 532s |
| A+: Savant may overrule Snap's "new" | 45/50 | 29/31 | 16/19 | 0 | 3 | 2 | 12/50 | $0.0161 | 532s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 19/50 | $0.0252 | 728s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 25/50 | $0.0316 | 895s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 28/50 | $0.0361 | 1023s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 28/50 | $0.0361 | 1023s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 31/50 | $0.0385 | 1083s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 31/50 | $0.0385 | 1083s |
| C: Savant alone | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 50/50 | $0.0499 | 1358s |
| Oracle (either model right) | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | n/a | n/a | n/a |

## C51-C100 (held out)

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Savant calls | Savant cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Savant writes | 46/50 | 32/33 | 14/17 | 1 | 3 | 0 | 16/50 | $0.0202 | 450s |
| A+: Savant may overrule Snap's "new" | 45/50 | 31/33 | 14/17 | 1 | 3 | 1 | 16/50 | $0.0202 | 450s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 44/50 | 29/33 | 15/17 | 2 | 2 | 2 | 26/50 | $0.0465 | 990s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 44/50 | 29/33 | 15/17 | 2 | 2 | 2 | 30/50 | $0.0540 | 1121s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 44/50 | 29/33 | 15/17 | 2 | 2 | 2 | 31/50 | $0.0546 | 1129s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 44/50 | 29/33 | 15/17 | 2 | 2 | 2 | 32/50 | $0.0558 | 1150s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 44/50 | 29/33 | 15/17 | 2 | 2 | 2 | 34/50 | $0.0571 | 1170s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 43/50 | 28/33 | 15/17 | 3 | 2 | 2 | 36/50 | $0.0585 | 1209s |
| C: Savant alone | 43/50 | 28/33 | 15/17 | 3 | 2 | 2 | 50/50 | $0.0674 | 1436s |
| Oracle (either model right) | 47/50 | 32/33 | 15/17 | 1 | 2 | 0 | n/a | n/a | n/a |

## Snap's confidence vs accuracy

| Snap's confidence | Existing-entry calls (right) | "New" calls (right) | Held-out existing-entry calls (right) |
|---|---|---|---|
| 0.00 to 0.50 | 17 (10) | 17 (17) | 10 (8) |
| 0.50 to 0.70 | 10 (10) | 6 (5) | 4 (4) |
| 0.70 to 0.85 | 5 (4) | 2 (2) | 2 (1) |
| 0.85 to 0.95 | 7 (7) | 3 (3) | 4 (4) |
| 0.95 to 1.00 | 33 (33) | 0 (0) | 14 (14) |

## Telling known from new

| Model | Calls "new" | Of those, right | Gold-new cases caught | Known bugs called new |
|---|---|---|---|---|
| Snap | 28 | 27 | 24/36 | 1 |
| Savant | 37 | 34 | 30/36 | 3 |

## Snap run to run (C01-C50 classified twice)

- Same choice in 50/50 cases; median confidence change 0.000, largest 0.000.

## Accuracy by domain

| Domain | Cases | A | B@0.85 | C |
|---|---|---|---|---|
| ai | 1 | 1 | 1 | 1 |
| appliance | 3 | 3 | 3 | 3 |
| blockchain | 14 | 12 | 14 | 14 |
| cloud | 2 | 2 | 2 | 2 |
| crypto | 12 | 11 | 11 | 11 |
| desktop | 1 | 1 | 1 | 1 |
| hardware | 2 | 2 | 2 | 2 |
| mobile | 7 | 7 | 7 | 7 |
| os | 5 | 4 | 4 | 4 |
| protocol | 5 | 4 | 4 | 4 |
| source | 16 | 15 | 15 | 15 |
| supply-chain | 2 | 1 | 1 | 1 |
| web | 30 | 28 | 29 | 28 |

## Cases at least one model got wrong

| Case | Bug | Gold | Snap | Savant |
|---|---|---|---|---|
| C03 | Wormhole Solana bridge (2022) | new (also M016) | M017 @0.44 ✗ | new |
| C13 | JWT algorithm confusion (2015) | new | M019 @0.37 ✗ | new |
| C26 | Web cache deception (2017) | M007 (also M020) | M021 @0.27 ✗ | M007 |
| C39 | Poly Network (2021) | M024 (also M005, new) | M019 @0.35 ✗ | new |
| C41 | Zip Slip (2018) | new | M002 @0.38 ✗ | new |
| C64 | Hash-flooding denial of service (2011) | M011 | M011 @0.94 | new ✗ |
| C65 | Okta bcrypt 72-byte cache key (2024) | M012 (also M001, M006) | M012 @0.21 | M020 ✗ |
| C67 | ALPACA cross-protocol attack (2021) | M015 (also M005, M007) | M007 @0.17 | new ✗ |
| C81 | polkit error treated as root (2021) | M001 (also M010) | new @0.54 ✗ | new ✗ |
| C83 | MySQL memcmp password bypass (2012) | M001 (also M010, new) | new @0.23 | M004 ✗ |
| C88 | Kaminsky DNS cache poisoning (2008) | new | M005 @0.37 ✗ | new |
| C90 | XZ Utils backdoor (2024) | new | M016 @0.80 ✗ | M016 ✗ |
| C100 | Logjam (2015) | new | M016 @0.23 ✗ | M015 ✗ |

## Entries policy A would add (Savant's write-up for each case Snap called new)

- C05 [new mechanism] **Unchecked length field drives out-of-bounds read**: A message carries a length or count field, and the receiver uses that value as the amount of data to copy or return without comparing it with the amount actually received or the capacity of the source buffer. A sender can claim a larger size than it sent, causing the receiver to read and disclose adjacent memory.
- C06 [new mechanism] **Verification bypassed by control flow, stale success returned**: A verification routine is supposed to run several checks and return success only if all pass, but a control-flow mistake (a duplicated jump, a missing brace, an early exit) skips the final check. The status variable still holds the success value from an earlier step, so the routine reports success without ever verifying the attacker-supplied data.
- C08 [new mechanism] **Unauthenticated message sequence permits stream truncation**: An integrity layer authenticates message contents together with an implicit sequence counter, but the counter is not bound to the handshake transcript or independently authenticated. An intermediary can insert messages that the peer ignores and delete an equal number of later messages, keeping the counter consistent so integrity checks pass while a security-relevant message silently disappears.
- C28 [new mechanism] **Copy-on-write invalidation race writes through to shared backing**: A lazy-copy path decides that a write to a private mapping needs a private copy, but a concurrent invalidation or discard can remove that private copy between the decision and the write. The write then lands in the shared backing object instead of the private copy, bypassing the read-only protection of the mapping.
- C40 [new mechanism] **Multi-valued input where a scalar is assumed**: A security-sensitive field is expected to hold one value, but the request parser accepts a list (array syntax, repeated parameters, duplicate keys). Consumers of that field disagree on list semantics: an identity check or lookup uses one element (first, or any-match), while the action uses every element or a different one, so an attacker-supplied value rides along with an effect authorized for the legitimate value.
- C43 [new mechanism] **Privilege keyed to a self-asserted name**: A platform stores and authorizes access to per-object resources (data directories, credentials, caches) using a name that the object itself declares, without binding that name to the object's authenticated origin or signer. A second object that declares the same name is therefore treated as the first one and inherits its resources.
- C44 [new mechanism] **Name-only dependency resolution across trust domains**: A dependency is resolved by unqualified name across multiple sources, and the resolver picks whichever source offers the preferred (e.g. highest) version rather than the source the project intended. An attacker who learns an internal name can publish an artifact with the same name and a higher version to a source the resolver also consults, so the build downloads and executes attacker code in place of the intended dependency.
- C45 [new mechanism] **Unauthenticated padding oracle**: A CBC-mode encrypted record's padding is not covered by integrity protection, and the receiver validates only part of the padding (for example, the final byte) or otherwise exposes whether padding is well-formed. An attacker who can submit modified ciphertexts and observe acceptance can use the receiver as a padding oracle to recover plaintext bytes, and can steer a connection toward the vulnerable mode by interfering with negotiation.
- C46 [new mechanism] **Replayed handshake message reinstalls key and resets nonce**: A handshake step that installs a session key and resets a per-session counter is not idempotent: when the same message is retransmitted, the recipient processes it again, reinstalls the key and resets the counter. Traffic sent afterwards reuses counter values under one key, so an observer can recover plaintext or forge messages.
- C48 [new mechanism] **Collateral valued at an attacker-manipulable price**: A protocol values collateral, or decides solvency and borrowing power, from a price read out of a live market that the attacker can move with their own trades. The attacker pushes the price of the asset they hold, borrows other assets against the inflated valuation, and defaults once the price returns.
- C49 [new mechanism] **Equality check on a value without the parameters that define it**: A verifier compares a key or identifier by value against a trusted one but ignores the parameters that define how that value is interpreted. The attacker supplies their own parameters under which a value they control equals the trusted value, so the comparison passes while the attacker's key is the one actually used.
- C50 [new mechanism] **Security-sensitive link built from attacker-controlled request data**: An application constructs the origin of a link that carries a secret or token (password reset, email verification, invitation) from a client-supplied value such as a request header instead of trusted configuration, so an attacker can make the link point at a domain they control and receive the secret when the victim follows it.
- C81 [DUPLICATE of M001] **Failed identity lookup falls back to a privileged default**: An authorization decision depends on resolving the caller's identity through a separate lookup, and when that lookup fails the error path substitutes a fixed default instead of propagating the failure. The default is itself a valid, maximally privileged identity, so an unauthenticated request is evaluated as if it came from the most trusted user.
- C82 [new mechanism] **Error return read as boolean success**: A helper signals failure by returning a nonzero (typically negative) error value, but the caller tests the result as a boolean, so the failure is interpreted as success and the guarded check passes. Input that drives the helper into its error path therefore bypasses the check instead of being rejected.
- C83 [new mechanism] **Narrowed comparison result collapses to equality**: A security decision uses the integer result of a comparison, but stores it in a narrower integer type. For some inputs the comparison returns a non-zero value outside the narrower type's range, and conversion turns it into zero, which the decision interprets as equality or success.
- C84 [new mechanism] **Stale capability flag on reused buffer**: A buffer object is recycled without clearing a flag that authorizes in-place merging or writing. A later operation trusts the stale flag and writes into a backing page or object that came from a read-only source, bypassing that source's permission check.
- C85 [new mechanism] **Discarded speculative work leaks through shared state**: A component performs work on data before validating it (executing past a bounds or permission check); when the guess is wrong the results are discarded, but the work has already changed shared observable state such as caches or timing. An attacker who can steer the speculation and measure that state recovers data the check was meant to protect.
- C86 [new mechanism] **Induced hardware fault corrupts adjacent data**: Repeated high-frequency access to one memory region causes a physical disturbance (electrical interference between adjacent rows) that flips bits in a neighbouring region the attacker cannot write directly. If that neighbour holds security-critical metadata, the flipped bits give the attacker rights the software never granted.
- C87 [new mechanism] **Security field outside integrity protection**: A protected object carries a security decision in a field that the object's integrity check does not cover. A party able to unpack and repackage the object can alter that field and have the altered decision accepted as authentic.
- C89 [new mechanism] **Build-time injection into a legitimately signed artifact**: A trusted build or packaging step is altered so the artifact it emits contains code that is not present in the source, and the artifact is then authenticated with the producer's legitimate signing credentials. Consumers verify only that the artifact is signed and distributed by the trusted producer, not that it corresponds to the source, so they install and execute attacker-chosen code.
- C92 [new mechanism] **Bounded write's return value used as actual length**: A bounded format or copy routine truncates its output to fit the destination buffer but returns the length the full output would have had. The caller treats that return value as the number of bytes actually written and later reads, copies or transmits that many bytes from the buffer, exposing memory past the truncated content.
- C93 [new mechanism] **Path traversal through a request-controlled file path**: A component builds a filesystem path by joining an intended base directory with a value taken directly from the request, without resolving or rejecting traversal sequences. The requester can therefore escape the base directory and cause the component to read files it was never meant to serve.
- C94 [new mechanism] **Unverified identifier merge keeps attacker credential**: Two accounts are linked or merged because they share an identifier (an email address), but ownership of that identifier was never verified on the older account, and the merge preserves the older account's authentication factors. Whoever registered the identifier first keeps working credentials on the merged account.
- C95 [new mechanism] **Dangling delegation to a claimable external resource**: A trusted identifier still points at an external resource that was released, and the external namespace lets anyone claim that resource name. Whoever claims it inherits the trust of the original identifier and can serve content or receive data under it.
- C96 [new mechanism] **Early-exit comparison leaks secret prefix through timing**: A verification routine compares a secret-derived value (MAC, token, password digest) against attacker-supplied data with an ordinary comparison that stops at the first differing byte. The time taken therefore depends on how many leading bytes match, so an attacker who can time the check recovers the expected value one byte at a time.
- C97 [new mechanism] **Entropy source silently removed from a security-critical generator**: A security-critical value (key, token, nonce) is derived from a generator whose entropy inputs were silently removed or reduced, so the output space collapses to a small, enumerable set. The generated secrets look well-formed and pass all functional and format checks, but they are predictable by brute force.
- C98 [new mechanism] **Long-lived secret derived from a small seed space**: A private key or other long-lived secret is generated deterministically from a random seed with far fewer bits of entropy than the secret itself, so the set of possible secrets is small enough to enumerate. Anyone who sees the public artifact derived from the secret (address, public key, token) can brute-force the seed space and recover the secret.
- C99 [new mechanism] **Guard scoped per entry point instead of per shared state**: A mutual-exclusion or reentrancy guard is meant to serialize access to shared state, but the guard is allocated per entry point (function, handler, instance) instead of per protected state. A nested call through a different entry point therefore sees an unlocked guard and runs while the outer operation is only partially complete.
