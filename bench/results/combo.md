# Snap + Particle vs Particle alone (100 cases)

Cost counts Particle only: SubQ lists Snap 1.3 as free. Model time adds up each call's latency (Snap's calls take a fraction of a second; Particle's take several seconds).

## All 100 cases

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Particle calls | Particle cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Particle writes | 91/100 | 61/64 | 30/36 | 1 | 6 | 2 | 28/100 | $0.0129 | 217s |
| A+: Particle may overrule Snap's "new" | 91/100 | 61/64 | 30/36 | 1 | 6 | 2 | 28/100 | $0.0129 | 217s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 97/100 | 62/64 | 35/36 | 1 | 1 | 1 | 45/100 | $0.0232 | 374s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 97/100 | 62/64 | 35/36 | 1 | 1 | 1 | 55/100 | $0.0285 | 466s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 97/100 | 62/64 | 35/36 | 1 | 1 | 1 | 59/100 | $0.0300 | 488s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 98/100 | 62/64 | 36/36 | 1 | 0 | 1 | 60/100 | $0.0304 | 495s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 98/100 | 62/64 | 36/36 | 1 | 0 | 1 | 65/100 | $0.0322 | 523s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 97/100 | 61/64 | 36/36 | 2 | 0 | 1 | 67/100 | $0.0329 | 534s |
| C: Particle alone | 97/100 | 61/64 | 36/36 | 2 | 0 | 1 | 100/100 | $0.0435 | 732s |
| Oracle (either model right) | 99/100 | 63/64 | 36/36 | 1 | 0 | 0 | n/a | n/a | n/a |

## C01-C50 (threshold 0.85 was picked on these)

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Particle calls | Particle cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Particle writes | 45/50 | 29/31 | 16/19 | 0 | 3 | 2 | 12/50 | $0.0066 | 113s |
| A+: Particle may overrule Snap's "new" | 45/50 | 29/31 | 16/19 | 0 | 3 | 2 | 12/50 | $0.0066 | 113s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 19/50 | $0.0107 | 177s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 25/50 | $0.0141 | 243s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 28/50 | $0.0154 | 261s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 28/50 | $0.0154 | 261s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 31/50 | $0.0164 | 278s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 31/50 | $0.0164 | 278s |
| C: Particle alone | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | 50/50 | $0.0224 | 395s |
| Oracle (either model right) | 50/50 | 31/31 | 19/19 | 0 | 0 | 0 | n/a | n/a | n/a |

## C51-C100 (held out)

| Policy | Correct | Existing right | New right | Duplicates written | New mechanisms lost | Misfiled | Particle calls | Particle cost | Model time |
|---|---|---|---|---|---|---|---|---|---|
| A: Snap decides, Particle writes | 46/50 | 32/33 | 14/17 | 1 | 3 | 0 | 16/50 | $0.0063 | 103s |
| A+: Particle may overrule Snap's "new" | 46/50 | 32/33 | 14/17 | 1 | 3 | 0 | 16/50 | $0.0063 | 103s |
| B@0.5: Snap's match stands at confidence >= 0.5 | 47/50 | 31/33 | 16/17 | 1 | 1 | 1 | 26/50 | $0.0125 | 196s |
| B@0.7: Snap's match stands at confidence >= 0.7 | 47/50 | 31/33 | 16/17 | 1 | 1 | 1 | 30/50 | $0.0143 | 223s |
| B@0.8: Snap's match stands at confidence >= 0.8 | 47/50 | 31/33 | 16/17 | 1 | 1 | 1 | 31/50 | $0.0146 | 227s |
| B@0.85: Snap's match stands at confidence >= 0.85 | 48/50 | 31/33 | 17/17 | 1 | 0 | 1 | 32/50 | $0.0150 | 233s |
| B@0.9: Snap's match stands at confidence >= 0.9 | 48/50 | 31/33 | 17/17 | 1 | 0 | 1 | 34/50 | $0.0157 | 244s |
| B@0.95: Snap's match stands at confidence >= 0.95 | 47/50 | 30/33 | 17/17 | 2 | 0 | 1 | 36/50 | $0.0164 | 256s |
| C: Particle alone | 47/50 | 30/33 | 17/17 | 2 | 0 | 1 | 50/50 | $0.0210 | 338s |
| Oracle (either model right) | 49/50 | 32/33 | 17/17 | 1 | 0 | 0 | n/a | n/a | n/a |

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
| Particle | 42 | 40 | 34/36 | 2 |

## Snap run to run (C01-C50 classified twice)

- Same choice in 50/50 cases; median confidence change 0.000, largest 0.000.

## Accuracy by domain

| Domain | Cases | A | B@0.85 | C |
|---|---|---|---|---|
| ai | 1 | 1 | 1 | 1 |
| appliance | 3 | 3 | 3 | 3 |
| blockchain | 14 | 12 | 14 | 14 |
| cloud | 2 | 2 | 2 | 2 |
| crypto | 12 | 11 | 12 | 12 |
| desktop | 1 | 1 | 1 | 1 |
| hardware | 2 | 2 | 2 | 2 |
| mobile | 7 | 7 | 7 | 7 |
| os | 5 | 4 | 4 | 4 |
| protocol | 5 | 4 | 5 | 5 |
| source | 16 | 15 | 16 | 16 |
| supply-chain | 2 | 1 | 2 | 2 |
| web | 30 | 28 | 29 | 28 |

## Cases at least one model got wrong

| Case | Bug | Gold | Snap | Particle |
|---|---|---|---|---|
| C03 | Wormhole Solana bridge (2022) | new (also M016) | M017 @0.44 ✗ | new |
| C13 | JWT algorithm confusion (2015) | new | M019 @0.37 ✗ | new |
| C26 | Web cache deception (2017) | M007 (also M020) | M021 @0.27 ✗ | M020 |
| C39 | Poly Network (2021) | M024 (also M005, new) | M019 @0.35 ✗ | new |
| C41 | Zip Slip (2018) | new | M002 @0.38 ✗ | new |
| C62 | Django password reset with Unicode emails (2019) | M016 (also M009, new) | M016 @0.33 | M007 ✗ |
| C64 | Hash-flooding denial of service (2011) | M011 | M011 @0.94 | new ✗ |
| C81 | polkit error treated as root (2021) | M001 (also M010) | new @0.54 ✗ | new ✗ |
| C88 | Kaminsky DNS cache poisoning (2008) | new | M005 @0.37 ✗ | new |
| C90 | XZ Utils backdoor (2024) | new | M016 @0.80 ✗ | new |
| C100 | Logjam (2015) | new | M016 @0.23 ✗ | new |

## Entries policy A would add (Particle's write-up for each case Snap called new)

- C05 [new mechanism] **Attacker-supplied length not bounded by actual data size**: A protocol handler trusts a length or count field supplied by the peer and uses it to copy or return data from a buffer without verifying that the claimed length fits within the actually received data. A short message with an inflated length causes the handler to read and disclose adjacent memory.
- C06 [new mechanism] **Verification bypassed by early success exit**: A verification routine can exit through a cleanup or error path before performing the actual security check, while the status variable still holds a success value. The routine therefore reports success without validating the attacker-supplied proof.
- C08 [new mechanism] **Sequence counter not bound across handshake state change**: Integrity protection authenticates packets using a sequence counter that is neither reset nor authenticated when handshake or key state changes. An intermediary can inject extra messages before the change and delete the same number of messages after it, keeping the counter aligned so integrity checks still pass while security-relevant messages silently disappear.
- C28 [new mechanism] **Race between copy-on-write permission check and backing-store invalidation**: A write to a private or read-only mapping is checked and copied separately from the actual store. A concurrent operation invalidates or replaces the backing page between the check and the write, so the write lands in the shared read-only object instead of a private copy.
- C40 [new mechanism] **Scalar parameter accepts attacker-supplied list**: A security-sensitive parameter that is expected to identify a single recipient or target is accepted as a list or array, and downstream logic processes every supplied element. An attacker adds their own value alongside the victim's, so the action is performed for both the victim and the attacker.
- C43 [new mechanism] **Application identity keyed by unauthenticated name**: A platform identifies installed applications solely by a self-asserted identifier and does not bind that identifier to the signing authority. An application signed by a different authority can claim the same identifier, replace the legitimate application, and inherit its data container or permissions.
- C44 [new mechanism] **Dependency source confusion**: A dependency resolver identifies packages only by name across multiple repositories and selects the highest version, so an attacker who publishes a same-named package to a less-trusted or public repository can cause it to be fetched instead of the intended private package.
- C45 [new mechanism] **Unauthenticated padding oracle**: Encrypted message padding is not covered by integrity protection, and the receiver's acceptance or rejection of modified ciphertext depends on decrypted padding bytes. An attacker who can submit modified ciphertext repeatedly uses that acceptance signal as an oracle to recover plaintext secrets byte by byte.
- C46 [new mechanism] **Replayed state-reset message causes nonce reuse**: A protocol accepts a duplicate or retransmitted message as a fresh state transition, causing the receiver to reset a counter or nonce that must never repeat. The reset makes the endpoint reuse values under the same key, breaking the uniqueness assumption.
- C48 [new mechanism] **Collateral valued by an attacker-manipulable market price**: A protocol values collateral using a market price that an attacker can move, especially when the collateral asset trades in a thin or self-referential market. The attacker inflates the reported collateral value, borrows other assets against it, and defaults on the debt.
- C49 [new mechanism] **Trust anchor matched without validating key parameters**: A trust decision compares only a public key value or identifier against a trusted anchor while accepting attacker-supplied domain parameters that determine what that value means. An attacker can choose parameters and a private key so that the derived public value equals the trusted anchor's value, making an attacker-controlled key appear trusted.
- C50 [new mechanism] **Security-sensitive link built from attacker-controlled request header**: The application constructs an absolute URL for a security-sensitive message (such as a password reset, invitation, or verification link) using a request header that the attacker can influence. The victim receives a link pointing to the attacker's domain, and any secret embedded in the link is disclosed when the victim follows it.
- C81 [DUPLICATE of M001] **Authorization lookup failure defaults to privileged identity**: An authorization decision depends on a lookup of the caller's identity or attributes. When that lookup fails, the error path substitutes a privileged default identity instead of denying the request, so a failed check grants access.
- C82 [new mechanism] **Error return interpreted as boolean success**: A helper signals failure with a nonzero error value, but its caller treats any nonzero return as true. An attacker-triggered error path is therefore read as a successful check, allowing invalid input to pass verification.
- C83 [new mechanism] **Narrowed comparison result becomes equality**: A comparison primitive returns an integer whose nonzero values can fall outside the range of the type used to store the result. Converting that result to a narrower type can truncate a nonzero difference to zero, which the caller interprets as equality.
- C84 [new mechanism] **Stale control flag on a reused object**: A reusable object or buffer retains a control flag from a previous use because one population path does not reset it. A later operation trusts the stale flag and writes into a shared backing resource that should have been protected.
- C85 [new mechanism] **Speculative execution bypasses a bounds check**: A processor speculatively executes instructions past a bounds check after mispredicting a branch, transiently accessing memory outside the permitted range. Although the speculative results are discarded, the memory access changes cache state, and the attacker recovers the out-of-bounds data through a timing side channel.
- C86 [new mechanism] **Repeated-access bit flip corrupts adjacent security metadata**: Rapid repeated access to a memory row causes electrical disturbance that flips bits in physically adjacent rows. If the attacker can place security-relevant metadata, such as page-table entries, in an adjacent row, the induced corruption changes access permissions or mappings and can escalate privileges.
- C87 [new mechanism] **Integrity protection omits a security-relevant field**: A security-relevant attribute is stored inside a protected container, but the container's integrity protection does not cover that attribute. A party able to modify and re-protect the container can change the attribute without invalidating the protection, so downstream authorization relies on attacker-altered data.
- C89 [new mechanism] **Trusted build pipeline injects signed backdoor**: An attacker who can modify a trusted build environment or build process causes the released artifact to contain attacker-controlled code. Because the artifact is produced and signed by the legitimate release authority, downstream users accept and install it through the normal update channel.
- C92 [new mechanism] **Required-length return value used as bytes written**: A formatting or encoding API returns the length the output would have required rather than the number of bytes actually stored. The caller uses that value as the true output length in a later operation, so truncated output causes the later operation to read or write past the end of the buffer.
- C93 [new mechanism] **Attacker-controlled file path without containment**: A request parameter is used directly as a filesystem path to select a file, without canonicalizing it or verifying that the resolved path stays within the intended directory. Traversal sequences in the parameter escape the intended directory and cause the server to read arbitrary files.
- C94 [new mechanism] **Account merge trusts unverified identifier**: An identity-linking or account-merge flow associates accounts based on an identifier that one side never proved it controls. An attacker pre-registers the victim's identifier with attacker-controlled credentials, and when the victim later authenticates through another provider with the same identifier, the accounts are merged while the attacker's credential remains valid.
- C95 [new mechanism] **Dangling alias to reclaimable external resource**: A trusted identifier (such as a DNS name) delegates to an external resource that no longer exists, but the external namespace allows anyone to recreate or claim that resource. An attacker claims the dangling resource and thereby serves content or receives traffic under the trusted identifier.
- C96 [new mechanism] **Timing side channel in secret comparison**: A secret-derived value is compared with an attacker-supplied value using an operation that exits early at the first mismatch, so the execution time depends on how many leading bytes match. Repeated timing measurements let the attacker recover the expected value one byte at a time.
- C97 [new mechanism] **Security-critical randomness drawn from a tiny predictable space**: A value used for keys or other security-critical secrets is generated from a randomness source that has far less entropy than assumed, so outputs fall into a small predictable set and can be brute-forced.
- C98 [new mechanism] **Secret key derived from a low-entropy seed**: A secret key is generated deterministically from a seed space small enough to enumerate. Because the corresponding public identifier is observable, an attacker can brute-force all possible seeds, derive each candidate secret key, and match it to the target public identifier.
- C99 [new mechanism] **Reentrancy guard scoped per function instead of shared**: A reentrancy guard allocates or checks lock state separately for each protected function instead of using one shared lock, so a call can re-enter a different protected function while the first is still executing. Mutual exclusion is defeated across functions that share mutable state.
