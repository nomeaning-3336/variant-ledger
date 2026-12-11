# Whole-registry consolidation

Run 2026-12-11 22:52 UTC by `tools/consolidate.py`: one Savant request (`subq-savant-1.4`, high reasoning) that read all 3,142 entries in full.

- Request: 1,334,942 input tokens in one prompt, 15,386 output tokens, 21.2 minutes
- Duplicate groups: 7, covering 15 entries; merging them would retire 8 entries (0.3% of the registry)
- Re-parentings suggested: 0
- Groups whose entries were written in different rounds: 7 (100%)
- Groups a chunked approach would miss: 5 (71%) have entries in different pieces when the registry is cut, in order, into 7 pieces of 200k tokens
- Groups a CWE-filtered shortlist would miss: 3 (43%) share no CWE
- Left out of the answer as unusable: 2 re-parentings that name unknown ids or change nothing

Nothing was changed: these are suggestions for review, like the entries themselves.

## Duplicate groups

- **N00924 Unquoted option value concatenated into a shell command string** ← N01372 Assumed-numeric parameter interpolated into a shell command, N01401 User-supplied command arguments interpreted by a shell. Both interpolate caller values unquoted into a shell command string.
- **N00736 Metadata check then open by name races with a path exchange** ← N02109 Path validated for confinement, then re-resolved by name for the write. Both check a path, then reopen it by name, allowing a symlink swap.
- **N02153 Containment check by string prefix without a separator boundary** ← N00861 Aliased path prefix without a segment boundary escapes its directory. Both are prefix containment checks bypassed by a sibling sharing the base's name prefix.
- **N01433 Self-aliased container mutation reallocates the source buffer** ← N01082 Self-aliased in-place mutation frees its source buffer. Both free a shared buffer during self-aliased mutation, leaving source pointers dangling.
- **N01094 Drive-relative path prefix escapes root confinement** ← N01245 Drive-relative path resolved at the drive root instead of the drive's current directory. Both mishandle drive-relative paths so validation and filesystem resolution disagree.
- **N01115 Raw result adopted after its temporary owner is destroyed** ← N03049 Accessor returns a pointer after releasing the reference it obtained. Both return a raw pointer after releasing the only owning reference.
- **N03096 Fixed shape index before rank validation** ← N02266 Fixed index into an unvalidated inner dimension. Both index fixed shape offsets without validating rank or extent first.

## Re-parentings

