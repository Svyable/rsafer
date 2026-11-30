#!/usr/bin/env python3
"""Loopback conformance experiment; synthetic keys only, not a gateway."""
import os
import socket
import subprocess
import tempfile
import time
from pathlib import Path

OPENSSL = os.environ.get('OPENSSL', 'openssl')
GROUP = 'X25519MLKEM768'
TRUST = ['-no-CApath', '-no-CAstore', '-no-CAfile']


def run(*args, **kwargs):
    return subprocess.run([OPENSSL, *args], capture_output=True, timeout=10, **kwargs)


def cert(directory, name):
    result = run('req', '-x509', '-newkey', 'ec', '-pkeyopt',
                 'ec_paramgen_curve:P-256', '-nodes', '-days', '1', '-sha256',
                 '-subj', f'/CN={name}', '-addext', 'basicConstraints=critical,CA:FALSE',
                 '-addext', f'subjectAltName=DNS:{name}',
                 '-keyout', str(directory / f'{name}.key'),
                 '-out', str(directory / f'{name}.pem'))
    result.check_returncode()


def case(directory, name, version='-tls1_3', group=GROUP, client='client', trust='server', success=False):
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    def file(peer, suffix):
        return str(directory / f'{peer}.{suffix}')
    with tempfile.TemporaryFile() as log:
        server = subprocess.Popen([OPENSSL, 's_server', '-accept', f'127.0.0.1:{port}',
            '-tls1_3', '-groups', GROUP, '-ciphersuites', 'TLS_AES_256_GCM_SHA384',
            '-sigalgs', 'ecdsa_secp256r1_sha256', '-no_ticket', '-Verify', '1',
            '-verify_return_error', *TRUST, '-CAfile', file('client', 'pem'),
            '-cert', file('server', 'pem'), '-key', file('server', 'key'),
            '-www', '-naccept', '1'], stdout=log, stderr=subprocess.STDOUT)
        try:
            for _ in range(100):
                log.seek(0)
                if b'ACCEPT' in log.read():
                    break
                if server.poll() is not None:
                    raise RuntimeError('server exited before readiness')
                time.sleep(0.02)
            else:
                raise RuntimeError('server readiness timeout')
            result = run('s_client', '-connect', f'127.0.0.1:{port}', version,
                         '-groups', group, '-ciphersuites', 'TLS_AES_256_GCM_SHA384',
                         '-sigalgs', 'ecdsa_secp256r1_sha256', '-verify_return_error',
                         '-verify_hostname', 'server', *TRUST, '-CAfile', file(trust, 'pem'),
                         '-cert', file(client, 'pem'), '-key', file(client, 'key'),
                         '-brief', '-ign_eof', input=b'GET / HTTP/1.0\r\n\r\n')
            delivered = b'HTTP/1.0 200 ok' in result.stdout
            if success:
                assert result.returncode == 0 and delivered, (name, result.stdout, result.stderr)
                assert b'TLSv1.3' in result.stderr and GROUP.encode() in result.stderr, result.stderr
                assert b'TLS_AES_256_GCM_SHA384' in result.stderr and b'Verification: OK' in result.stderr, result.stderr
            else:
                assert not delivered and result.returncode != 0, (name, result.stdout, result.stderr)
            print(f'PASS {name}')
        finally:
            server.terminate()
            try:
                server.wait(timeout=3)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait()


def main():
    version = run('version')
    version.check_returncode()
    print(version.stdout.decode().strip())
    with tempfile.TemporaryDirectory() as tmp:
        directory = Path(tmp)
        for name in ('server', 'client', 'unknown'):
            cert(directory, name)
        case(directory, 'hybrid mutual authentication', success=True)
        case(directory, 'reject TLS 1.2', version='-tls1_2')
        case(directory, 'reject classical-only group', group='X25519')
        case(directory, 'reject unknown client', client='unknown')
        case(directory, 'reject unknown server trust', trust='unknown')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Do not disable conformance assertions')
    main()
