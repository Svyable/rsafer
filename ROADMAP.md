# Development ledger

Research only. No live trading deployment. Gate milestones on evidence rather than version labels.

| Milestone | State | Acceptance |
|---|---|---|
| 0.1 architecture | merged | RFC 0001 and validation plan |
| 0.2a hybrid conformance | local experiment passed | reproducible script and negative cases |
| 0.2b Rust gateway | next | provider selection, build and independent handshake matrix; bounded loopback FIX relay, no weaker fallback |
| 0.2c identity assurance | planned | RSA-free complete chain checks, PQ authentication capability and negative tests |
| 0.3 secret-backed | planned | RFC external PSK interoperability and identity binding; no silent fallback |
| 0.4 inventory | planned | durable allocator with concurrency, crash and rollback invariants |
| 0.5 ART-I | blocked by proof | select authentication construction, bound aggregate forgery and prove record lifecycle |
| 0.6–1.0 | planned | FIX interoperability, reproducible performance, independent security review and deployment gates |

Record results and failures in research/; never infer production readiness from a passing local lab.
