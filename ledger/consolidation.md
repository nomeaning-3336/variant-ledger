# Whole-registry consolidation

Run 2026-12-14 07:53 UTC by `tools/consolidate.py`: one Savant request (`subq-savant-1.4`, high reasoning) that read all 5,135 entries in full.

- Request: 2,026,434 input tokens in one prompt, 12,289 output tokens, 4.2 minutes
- Duplicate groups: 3, covering 6 entries; merging them would retire 3 entries (0.1% of the registry)
- Re-parentings suggested: 3
- Groups whose entries were written in different rounds: 2 (67%)
- Groups a chunked approach would miss: 1 (33%) have entries in different pieces when the registry is cut, in order, into 10 pieces of 200k tokens
- Groups a CWE-filtered shortlist would miss: 2 (67%) share no CWE

Nothing was changed: these are suggestions for review, like the entries themselves.

## Duplicate groups

- **N00061 Low-entropy PRNG for a security-relevant protocol value** ← N00077 Predictable credential from a non-cryptographic PRNG. Both use predictable non-cryptographic PRNG output as a security value.
- **N00099 Non-constant-time comparison of a secret or MAC** ← N00157 Secret compared with an early-exit equality test. Both compare a secret with short-circuit equality, recoverable byte by byte from timing.
- **N00474 Multi-valued verification result tested for truthiness** ← N05019 Awaitable authorization verdict treated as truthy on a synchronous path. Both test a non-boolean result for truthiness instead of exact success.

## Re-parentings

- N05049 Frame-reader loop without input progress: under N00015 Delimiter scan loop without a progress guarantee (was M011). A frame-reader retry loop is a scan loop lacking a progress guarantee.
- N04283 Peer half-close treated as retryable read in a handshake loop: under N00015 Delimiter scan loop without a progress guarantee (was M011). A half-close retry loop is a read loop lacking a progress guarantee.
- N05063 Expansion limits enforced on one entity source only: under N01263 Recursive XML entity expansion in untrusted document parsing (was N02760). Numeric-reference expansion is one way entity expansion exhausts memory.
