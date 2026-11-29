# Research and validation gates

Status: planned, not executed. No results claimed.

## Milestones

1. Survey prior art and specify security contracts; select audited TLS provider and confirm RFC 10024/9973 interoperability.
2. Build a Rust adapter (no homegrown primitives), synthetic FIX initiator/acceptor, strict bilateral profile policy, and reproducible TLS 1.3 baseline. Separate key-control plane from trading data path.
3. Implement an abstract one-time inventory allocator and model it with TLA+ or equivalent. Explore concurrent allocation, restart, torn write, duplicate ack, snapshot rollback, failover, exhaustion and peer desync. Invariant: no secret range protects distinct records; unauthenticated data never reaches the FIX engine.
4. Select and formally analyze ART-I authentication construction, per-record maximum length and cumulative forgery budget under adaptive adversary. Use symbolic tools for protocol state and computational/information-theoretic proofs for primitive guarantees; symbolic secrecy alone is not sufficient.
5. Publish deterministic non-secret test vectors, independent implementations, parser fuzzing, cross-profile negative tests and incident exercises. Never use public test keys in production.
6. Benchmark and submit a research paper and interoperability draft to relevant reviewers; seek FIX Trading Community and IETF feedback before standards claims.

## Negative test matrix

| Test | Required outcome |
| --- | --- |
| RSA-only chain / unsupported PQ profile | Reject |
| Missing/incorrect PSK under ART-S | Reject; no certificate-only fallback |
| Replay/forged header/wrong peer or direction | No delivery |
| Profile downgrade/unauthenticated upgrade | Reject |
| Crash after reservation or send | Uncertain range burned |
| Snapshot rollback | Fail closed until trusted freshness established |
| Legitimate FIX resend | New protected record; FIX semantics preserved |
| Forged exhaustion / offset | No unbounded inventory consumption |
| Real key exhaustion | Stop affected profile; alert and reconcile |
| Endpoint compromise | Explicitly outside secrecy guarantee |

## Performance evidence

Measure throughput, p50/p99/p99.9 end-to-end latency and jitter, CPU/core utilization, allocations, handshake and reconnection cost, burst/backpressure, pad burn, replenishment lead time and crash recovery. Compare matched hardware and payloads with TLS 1.2 ECDHE, standard TLS 1.3, hybrid TLS 1.3, secret-backed TLS, and ART-I prototype. Publish raw synthetic inputs, versions, CPU pinning and methodology; distinguish loopback from production-like networks. Never invent latency numbers.

## Release gates

Research drafts can be published openly. Production claims require independent cryptographic review, formal argument with assumptions, interoperable test vectors, threat-mode-specific testing, incident runbooks, operations acceptance and documented limitations. A working demo is not proof. No live market credentials or traffic in tests. Existing license retained.
