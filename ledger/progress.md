# Ledger build progress

Updated 2026-12-13 13:22 UTC, round 116, phase B (Snap settles its confident matches). Imported 44 new entries from the batched Savant workers.

- Advisories done: 26,671 of 33,448 (79.7%), 0 per hour this run
- Registry: 24 starting entries + 4,712 new
- Outcomes: 12,806 decided by Savant, 905 settled by Snap, 8,610 decided by subq-savant-1.4, 2,500 decided by Claude Haiku 5.5, 605 decided by GPT-6.1-Terra, 301 decided by Claude Haiku, 944 too vague, 21 failed (retried on the next start)
- Last 600 advisories Savant decided: 27% needed a new entry; Savant agreed with 93% of the last 100 confident Snap matches it also decided
- Savant tokens: 2,644.2M in, 51.6M out ($290.24 at list price; SubQ lists it as free until December 13)
- Decided by batched SubQ Savant workers (tools/sav_batches.py); imported with tools/import_inbox.py

## Most-used entries

- N00001 (1099): Unnormalized user-controlled path component reaches a filesystem operation
- N00044 (557): Request parameter reflected into HTML without context-aware encoding
- M019 (474): Attacker data reaches an interpreter
- N00223 (473): Protection applied on one entry point to an operation but missing on a sibling entry point
- M017 (420): Object reference not checked against the caller (IDOR)
- N00062 (341): Privileged endpoint omits caller permission check
- N00050 (323): State-changing action authorized only by ambient session credential
- N00018 (321): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00154 (292): Raw sensitive value copied into a secondary output
- N00206 (207): External entity resolved from untrusted XML
- M018 (185): Server fetches an attacker-influenced URL (SSRF)
- N00034 (181): Special key in dynamic assignment reaches prototype accessor
- N00205 (170): Open redirect through an unvalidated destination parameter
- N00010 (166): Code or resource fetched over an unauthenticated channel
- N01471 (161): Persisted form fields rendered as live HTML
- N00203 (157): Malicious package published under a name consumers install
- N00215 (136): Framing character in attacker value splits an output record
- N00309 (126): Dangling delegation to an unclaimed third-party namespace
- N00335 (118): Stored author content rendered unescaped in an administrative listing
- N00227 (116): Untrusted URL emitted as link target without scheme restriction

## Newest entries

- N04712 (under M024) **Untrusted document in an embedded browser reaches the host filesystem**: An embedded browser engine executes attacker-supplied markup while its request layer still honors local-file URLs for script-initiated requests. Document script can therefore read files that are available to the process and return their contents through the rendered output or a generated artifact.
- N04711 (under M024) **Untrusted content chooses privileged child-window options**: An embedded browser lets the content it renders open a child window and supply the options that configure it. Some options grant the child host capabilities such as local filesystem access, so untrusted content obtains a privileged browsing context without any validation of the request.
- N04710 (under M022) **Caller manifest metadata overwrites reserved security labels**: A deployment agent applies a label map taken from a caller-supplied manifest onto a managed object such as a namespace, without filtering keys that belong to reserved security namespaces. A caller who can write the manifest overwrites the labels that drive admission policy, weakening enforcement for workloads placed in that object.
- N04709 (under N00154) **Full client configuration serialized into peer handshake**: A client serializes its entire connection-options object into an in-band handshake message to the peer instead of sending only the fields the protocol defines. Optional members of that object can hold secret material, such as a transport-layer client private key, so the peer receives credentials it never needs to complete the connection.
- N04708 (under N00020) **Deserialization of attacker-writable cache file**: A program loads a cache or state file with a native object deserializer from a predictable location that other local principals can write. No integrity check, signature or ownership verification happens before reconstruction, so planted serialized content executes during load.
- N04707 (under M019) **Request header selects unsafe deserializer**: A service keeps several serializers for request bodies and chooses one from a client-supplied content-type or serializer header. The safe default applies only when the header is absent; naming a native object-serialization format routes the body to a deserializer that reconstructs arbitrary objects and runs their hooks.
- N04706 (under M019) **Archive stream metadata deserialization**: A file-inspection or stream operation is given an attacker-influenced path that uses an archive stream wrapper. Merely accessing the archive makes the runtime deserialize stored metadata, instantiating objects and invoking lifecycle methods before the caller validates anything.
- N04705 **Development-only destructive path shipped in release**: A code path intended only for development is included in release builds and, when its command runs, removes and recreates a fixed system directory. The destructive operation is not gated by the environment, so ordinary use of the command wipes shared system data.
- N04704 (under N00437) **Unowned path collision with pre-write metadata commit**: A lifecycle tool derives a file path from a mutable entity name and mutates its metadata store before materializing the file. If the path already belongs to a different owner or the write is refused, the stored relation or status is still committed while the foreign file body is overwritten, so the metadata graph and the filesystem diverge.
- N04703 (under M007) **Interim response consumes a pipelined request's pairing slot**: A client-side protocol codec pairs each inbound response with the next queued outbound request, and it does so for informational (1xx) responses that carry no final status, so later pairings shift by one. When a body-less request method sits behind a method that has a body, the body-less rule is applied to the wrong response and the earlier entity bytes stay on the stream, where they are parsed as the start of the next message.
- N04702 (under N00024) **Unbounded dependency range admits a later compromised release**: A dependency is declared with a lower bound only (or another unbounded range), so a fresh resolution may select any later release. When a later release of that dependency is compromised, installation pulls and executes the malicious version even though the application's own code and reviewed dependency version did not change.
- N04701 (under N03013) **Callback payload aliases module-level default configuration**: A per-event data object handed to an application callback is not a copy but a direct reference to the library's live default configuration set, which itself aliases a module-level constant. Mutating it during the callback permanently widens the defaults used by every later operation, and removing the callback or resetting configuration does not restore them.
- N04700 **Empty in-band name accepted by structured converter**: A converter for an untrusted structured document reads a caller-supplied name field and derives an identifier from it without rejecting an empty value. The derived identifier is handed to a component that assumes a non-empty name and dereferences state keyed by it, aborting the process.
- N04699 (under N00632) **Options mapping mutated in place with permissive verification defaults**: A library mutates a caller-supplied options mapping in place when a weaker verification mode is selected, adding explicit false values for individual checks. A later call reuses the same mapping and enables only the top-level verification switch, so the stale per-check false values silently keep claim validation disabled.
- N04698 **Proxy selector collision shadows implementation function**: A forwarding proxy dispatches on the leading selector of calldata using its own administrative function set before delegating to an implementation. An implementation function that shares a selector with a proxy function is handled by the proxy instead; if the calldata was encoded for the implementation's different signature, the proxy's argument decoding fails and the call reverts without reaching the implementation.
