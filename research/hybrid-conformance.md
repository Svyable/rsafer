# Hybrid handshake conformance lab

Research milestone 0.2a, 2026-11-29. Not a FIX gateway or production security configuration.

## Reproduce

Requires Python 3 and OpenSSL with the X25519MLKEM768 TLS group (tested with OpenSSL 3.5.5). Run without Python optimization:

    python3 labs/hybrid.py

The script binds only loopback, generates three short-lived self-signed P-256 certificates in a temporary directory, and removes them when finished. OPENSSL may point to a particular executable. Never supply real credentials. Uses HTTP as a synthetic application-delivery oracle, not FIX. A port allocation race can cause the lab to fail; no live services should be exposed.

## Evidence

Actual local execution on 2026-11-29, before adding the guard against disabling assertions:

    OpenSSL 3.5.5 27 Jan 2026 (Library: OpenSSL 3.5.5 27 Jan 2026)
    PASS hybrid mutual authentication
    PASS reject TLS 1.2
    PASS reject classical-only group
    PASS reject unknown client
    PASS reject unknown server trust

The positive case requires TLS 1.3, X25519MLKEM768, TLS_AES_256_GCM_SHA384, successful server certificate verification and receipt of an HTTP response. Both endpoints require peer certificates anchored in the explicit synthetic trust files. Negative cases require a nonzero client exit and no HTTP success response. These are narrow handshake regression tests, not proofs or exhaustive negative testing; a generic client error alone does not identify the underlying cause.

## Boundaries

- Classical ECDSA identity authentication is deliberately retained in this baseline. This is hybrid key establishment only, not a full post-quantum authentication solution.
- No RSA certificate chains are used in this lab, but general certificate-path algorithm enforcement is unimplemented.
- Session tickets disabled on the server; no 0-RTT exercised. Production resumption and key lifecycle are not tested.
- No traffic benchmarks, FIX parser, FIX engine, Rust implementation, PSK, or information-theoretic claims.
- The eventual adapter should use a supported Rust TLS provider and replicate these assertions, add algorithm-restricted path validation, then add PQ identity and negative tests. Rust compilation was not available locally.

References: [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html), [rustls provider defaults](https://rustls.dev/docs/rustls/manual/_05_defaults/index.html), [FIXS](https://fixtrading.org/standards/fixs/).
