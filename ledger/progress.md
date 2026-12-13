# Ledger build progress

Updated 2026-12-13 15:52 UTC, round 125, phase B (Snap settles its confident matches). Imported 48 new entries from the batched Savant workers.

- Advisories done: 29,645 of 33,448 (88.6%), 0 per hour this run
- Registry: 24 starting entries + 4,869 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 11,477 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 1,051 too vague, 9 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1111): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (745): Request parameter reflected into HTML without context-aware encoding
- M019 (584): Attacker data reaches an interpreter
- N00223 (527): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (455): Object reference not checked against the caller (IDOR)
- N00062 (405): Privileged endpoint omits caller permission check
- N01471 (344): Persisted form fields rendered as live HTML
- N00018 (323): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00050 (323): State-changing action authorized only by ambient session credential
- N00154 (316): Raw sensitive value copied into a secondary output
- N00206 (251): External entity resolved from untrusted XML
- M018 (215): Server fetches an attacker-influenced URL (SSRF)
- N00205 (195): Open redirect through an unvalidated destination parameter
- N00203 (190): Malicious package published under a name consumers install
- N00034 (182): Special key in dynamic assignment reaches prototype accessor
- N00335 (179): Stored author content rendered unescaped in an administrative listing
- N00010 (167): Code or resource fetched over an unauthenticated channel
- N00227 (149): Untrusted URL emitted as link target without scheme restriction
- N00215 (143): Framing character in attacker value splits an output record
- N00309 (126): Dangling delegation to an unclaimed third-party namespace

## Newest entries

- N04869 (under M019) **Unescaped key in non-parameterizable SQL path literal**: A query builder appends an attacker-controlled JSON path key or index into a single-quoted JSON path literal in SQL without escaping the quote delimiter. Identifier escaping exists elsewhere in the same compiler, but this non-parameterizable construct is emitted raw, so the key closes the literal and injects SQL.
- N04868 (under M019) **Quote-doubling escaper leaves backslash escape active**: A string escaper makes a value safe for a quoted SQL literal by doubling the quote delimiter but leaves backslash characters unchanged. The database's string parser also treats backslash as an escape character, so an attacker-supplied backslash escapes the first quote and the following doubled quote closes the literal, allowing appended SQL.
- N04867 (under M019) **Type-dispatched parameter escaper leaves branches unescaped**: A query helper escapes parameter values by dispatching on their runtime type, but some branches fail to neutralize delimiters the database engine honors: a string branch escapes quotes while leaving backslashes, and a non-scalar branch serializes structured values into a quoted literal without escaping. Attacker-controlled values therefore terminate the enclosing literal and the remainder is parsed as SQL.
- N04866 (under M009) **Policy path not rebased with filesystem root**: A share handler rebases the served filesystem root to a shared subdirectory but continues to evaluate access rules against request paths relative to that subdirectory, while the rules were written relative to the owner's original root. Deny rules for descendants of the share therefore stop matching and blocked files are served.
- N04865 (under M017) **Federated peer mutation not scoped to its authorized objects**: A server accepts membership-sync messages from a federated peer and applies the named channel or user changes without verifying that the peer is authorized for the target object. A peer can therefore remove users from channels it does not serve, including private ones.
- N04864 **Type-erased container drops payload with the wrong destructor**: A type-erased container holds a value of one type wrapped around a value of another. A recovery operation extracts one of the two values and then destroys the remainder using the destructor of the type it just extracted rather than the destructor of the type actually stored, so the wrong drop glue runs on the wrong bytes.
- N04863 **Most-derived type assumed for native base layout**: A native object embeds a value of a base native type, but code that recovers that value from a foreign object dispatches on the object's most-derived type instead of on the type that actually laid out the embedded data. When the object is a subclass of a subclass, the accessor applies the wrong layout and reads or writes memory as if it were a different type.
- N04862 (under M011) **Retry loop keyed on a self-unequal value**: An optimistic update loop retries until a compare-and-set succeeds, but the success test compares the stored value with itself using equality that is false for some legitimate values (such as a not-a-number float). The loop therefore re-runs the caller's transform forever instead of terminating, pinning a CPU.
- N04861 (under N00015) **Inherited loop progress read from an overridden accessor**: A loop advances by asking an object for its current position and repeats until a cached completion value is set. A subclass returns a constant position from that accessor, and its seek operation resets the cached completion value, so the loop re-parses the same item forever without consuming input.
- N04860 (under M002) **Client-controlled HTTP method override trusted by downstream handlers**: An HTTP layer derives the effective request method from a client-supplied verb or an override header or parameter without validating it against the methods the application supports. Downstream components that make routing, authorization or query-construction decisions from the method then act on attacker-chosen semantics.
- N04859 (under N00044) **Markup builder trusts caller-supplied structural names and URL values**: A markup builder escapes attribute values but treats caller-supplied attribute names, element names and URL-valued attributes as developer-controlled structure. When untrusted data reaches those positions, it becomes live attributes or elements, or an executable URL scheme, so the builder's XSS protection does not cover what the browser parses.
- N04858 (under M019) **Untrusted attribute-name map applied through a raw DOM setter**: A component copies every key/value pair from a caller-supplied configuration map onto the elements it creates with a raw attribute setter, without validating attribute names against an allowlist. A name that denotes an event handler therefore becomes executable script in the page origin when the element is rendered or focused. Value escaping may be correct; the missing control is over the attribute namespace itself.
- N04857 (under M011) **Propagation header parsed without size or entry cap**: A parser for an attacker-controlled propagation header iterates the entire value character by character and materializes every entry, enforcing neither a total byte limit nor an entry-count limit. Because the parsed value is also re-emitted on outgoing requests, the cost can multiply across services.
- N04856 (under M011) **Peer-stuffed certificate name list**: A TLS endpoint generates its certificate dynamically from names requested by connecting clients, without authenticating the requester or bounding the accumulated name list. Repeated handshakes append attacker-chosen subject alternative names until the certificate exceeds the maximum message size accepted by TLS clients, denying new connections.
- N04855 (under M020) **Untrusted producer populates shared artifact cache**: A remote artifact cache is shared between build contexts of different trust, and entries are accepted first-to-cache-wins under a key that does not include the producing context's trust. An artifact built from untrusted changes is therefore served to a trusted build under the same identity, before encryption, access control or checksum validation can distinguish it.
