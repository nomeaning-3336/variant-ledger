# Ledger build progress

Updated 2026-12-08 15:01 UTC, round 4, phase A (Savant decides every advisory). Stopped: STOP file found.

- Advisories done: 200 of 26,295 (0.8%), 227 per hour this run, about 115 hours to go
- Registry: 24 starting entries + 121 new
- Outcomes: 195 decided by Savant, 0 settled by Snap, 5 too vague, 0 failed (retried on the next start)
- Last 200 advisories Savant decided: 62% needed a new entry; Snap's confident matches agreed with Savant 87% of the time (n=45)
- Savant tokens: 1.1M in, 0.6M out ($0.43 at list price; SubQ lists it as free until December 13)
- Stops at 2026-12-12T23:00:00+00:00 UTC, or when a file named STOP is created in this folder

## Most-used entries

- M019 (17): Attacker data reaches an interpreter
- N00001 (11): Unnormalized user-controlled path component reaches a filesystem operation
- M017 (6): Object reference not checked against the caller (IDOR)
- M024 (5): Privileged interface reachable by untrusted callers
- N00018 (4): Catastrophic backtracking in pattern matching on attacker-controlled input
- N00024 (4): Compromised publisher identity ships code under a trusted name
- N00044 (4): Request parameter reflected into HTML without context-aware encoding
- M007 (3): Parser differential
- M018 (3): Server fetches an attacker-influenced URL (SSRF)
- N00010 (3): Code or resource fetched over an unauthenticated channel
- M011 (2): Charged cost doesn't bound actual work
- N00009 (2): Client-controlled forwarding header trusted as peer identity
- N00013 (2): Name-based access policy bypassed through alias or indirection
- N00020 (2): Predictable shared temporary path pre-created by an attacker
- N00027 (2): Unbounded request body buffered before size validation
- N00034 (2): Special key in dynamic assignment reaches prototype accessor
- N00041 (2): Attacker-selected class or behavior instantiated from request configuration
- N00049 (2): Subscription event delivery bypasses per-object permission filters
- N00050 (2): State-changing action authorized only by ambient session credential
- N00061 (2): Low-entropy PRNG for a security-relevant protocol value

## Newest entries

- N00121 (under M019) **Type-dispatched parser input flips write mode or opens a datasource**: An API meant to consume attacker-supplied data forwards the value to a format-library constructor that dispatches on its runtime type. A mapping, or the string holding its JSON representation, is applied as open options and overrides a safe default such as read-only mode, so a file with an attacker-chosen name and contents is created. Any other string is treated as a datasource location and opened, which can trigger outbound network requests through virtual filesystem handlers.
- N00120 (under M011) **Unvalidated element count drives per-element allocation**: A parser reads an element count (such as a band or channel count) from an untrusted file as a wide integer and passes it directly to a loop that performs allocation per element, without comparing it to the remaining input size or a sane maximum. A tiny crafted file declaring a huge count forces allocation far beyond available memory, so the process is terminated by the operating system; on platforms where the count exceeds the integer iteration limit, the same value instead raises an overflow error.
- N00119 (under M019) **Unescaped metric identifiers injected into exposition text**: A metrics library interpolates attacker-influenced metric names, label keys, or label values into a line-oriented text exposition format without escaping format delimiters. Newlines, braces, quotes, or comment markers let the attacker terminate the intended record and inject additional labels, metric lines, or bogus metrics; distinct injected labels also create unbounded stored series and memory growth. Restricting names and label keys to a strict identifier grammar closes part of the surface, but unvalidated label values remain injectable.
- N00118 **Wrong-type structured field reaches typed accessor**: A handler consumes attacker-supplied structured data and reads a field with a typed accessor that assumes the expected tag type. When the field carries a different type but the overall structure is valid, the accessor throws, and the packet-processing path does not catch the exception, so it terminates the whole process.
- N00117 **Fallible decode of untrusted field unwrapped in parser**: A protocol parser decodes a length-prefixed or varint field from untrusted network input using a fallible decoder, then calls unwrap (or an equivalent panic-on-error) on the result instead of propagating the error. A truncated or malformed encoding makes the decoder return an end-of-input error, and the resulting panic aborts the worker or process handling the connection.
- N00116 **Untrusted script runs in-process in a memory-unsafe language runtime**: A host application executes attacker-supplied scripts in an embedded native language runtime inside its own process. A memory-safety flaw reachable from script (an out-of-bounds heap write) lets the script corrupt heap memory and redirect execution, so script-level access escalates to native code execution with the host's privileges. The script path may also be exempt from the signing or trust gate applied to other script types, and an initialization section can execute before the remaining checks complete.
- N00115 (under M018) **SSRF address classifier misses IPv6 special-use ranges**: A server-side fetch guard decides reachability by classifying the destination IP address against private/reserved ranges and allowing the request when the address looks public. The IPv6 range table is incomplete, so special-use prefixes, or IPv6 forms that embed an IPv4 destination, are classified as public and the fetch proceeds. The guard's verdict is treated as authorization to connect, and the network stack then routes the address to an internal or non-routable destination.
- N00114 (under M009) **Directory share confined to the parent of the shared directory**: A handler that serves a shared directory computes its confinement root by taking the parent directory of the shared path, a transformation that is only correct for single-file shares. The sandbox is therefore rooted one level above the intended directory, so the share exposes every sibling entry of the shared directory for listing and download.
- N00113 (under N00082) **Upload execution guard removable through the application's file API**: Uploaded files are stored in a served directory whose only guard against execution is a per-directory server configuration file, and the application's own file-management API can delete that file because it does not treat configuration or dot files as protected. The upload name check is a blacklist over the raw filename rather than the name the server interprets, so a script whose executable extension is followed by trailing spaces passes. The stored script is then requested and executed by the server.
- N00112 **Identity switch leaves supplementary groups from the privileged parent**: A launcher switches the process to an unprivileged user by setting only the user ID and primary group ID, without resetting or initializing the supplementary group list. The process keeps supplementary groups inherited from the privileged parent (or otherwise manipulable by the running user), so group-based access restrictions are bypassed and the process can reach files or executables it was supposed to be denied.
- N00111 (under M003) **Transition state supplied in request body bypasses per-action permission**: An endpoint that performs one workflow transition authorizes only the permission attached to that transition, while the object's resulting state is taken from a field in the request body. A caller who may submit an item for approval changes that field to a privileged state, so the item reaches a state the caller has no permission to set through the dedicated path.
- N00110 (under M007) **Joined short-option token hides a blocked option from a denylist guard**: A security guard reconstructs the option tokens a command builder will emit from an options map and checks them against a denylist. The reconstruction models a single-character option and its value as separate tokens, but in a joined formatting mode the builder emits one `-x<value>` token, which the downstream command-line parser clusters into additional short options. The blocked option (for example one that runs a command) therefore executes without ever appearing in the guard's candidate list.
- N00109 (under M007) **End-of-data marker accepted in a variant an upstream hop treats as content**: A line-oriented message protocol ends the data phase with an in-band marker line, and the receiving implementation accepts marker variants (different line-ending or dot-encoding forms) that an upstream hop treats as ordinary message content, or the reverse. An attacker embeds such a variant in a message body, so the receiver terminates the message early and parses the following attacker-chosen lines as a new protocol exchange carrying a forged envelope sender.
- N00108 (under M010) **Handshake token validated by public constants instead of a keyed MAC**: A peer-returned handshake token (state cookie) is meant to prove the server issued it, but it is validated only by fixed magic bytes and by comparing a packet header field against a copy of that same field carried inside the returned token. Every value the check relies on is public or attacker-chosen, and the transport checksum is not verified on the receive path, so an attacker forges an acceptable token and completes the handshake as a trusted peer.
- N00107 (under M019) **Unescaped helper option interpolated into HTML**: A view or form helper accepts a label-like string option (legend, title, name) and interpolates it into generated HTML without escaping, treating the caller's value as trusted markup. Callers commonly pass a stored, user-controlled attribute to that option, so a value persisted by an unprivileged user runs as script in the browser of a privileged viewer.
