# rsafer

**Assumption-resilient security for financial networks.**

What if the next cryptographic emergency is not a quantum computer, but a mathematical discovery?

rsafer is an open research project for protecting FIX and other institutional point-to-point connections when cryptographic assumptions fail. It does not claim that RSA-2048 has been broken, that P=NP, or that any new primitive is proven.

## The proposal: Assumption-Resilient Transport (ART)

- **ART-H (Hybrid):** TLS 1.3 with authenticated, RSA-free post-quantum/traditional hybrid key establishment (RFC 10024).
- **ART-S (Secret-backed):** additionally require an independently provisioned pairwise external PSK, bound to identities and policy, using standards-based TLS mechanisms. No certificate-only fallback.
- **ART-I (Information-theoretic):** research profile using fresh independent one-time pads and bounded-information-theoretic authentication. Requires trusted endpoints, shared secret inventory, non-reuse, and physically independent provisioning; not a drop-in replacement for TLS.

The proposed contribution is a common policy and secret-inventory control plane, a FIX-aware adapter, explicit security guarantees, and a tested transition process between pre-authorized profiles. Existing cryptographic primitives are not new inventions.

## Start here

- [RFC 0001: architecture and research plan](specs/0001-art.md)
- [Adversarial validation and publication gates](research/validation.md)

## Status

Pre-implementation research draft. **Not production-ready.** No cryptographic implementation, proof, performance result, FIX compliance certification, or external audit is claimed. Never use experimental modes for live trading.

Contributions from cryptographers, FIX engine maintainers, exchange connectivity engineers and formal methods researchers are welcome. Report vulnerabilities privately via GitHub's private reporting feature if enabled; do not post live keys or confidential trading information.

## License

See [LICENSE](LICENSE).
