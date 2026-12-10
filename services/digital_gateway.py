"""Static scan fixture for the fictional digital banking gateway."""

import ssl
from hashlib import sha256
from cryptography.hazmat.primitives.asymmetric import ec, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def new_partner_client_context():
    return ssl.create_default_context()


def new_session_key_share():
    return x25519.X25519PrivateKey.generate()


def new_gateway_certificate_key():
    return ec.generate_private_key(ec.SECP256R1())


def certificate_signing_scheme(hashes_algorithm):
    return ec.ECDSA(hashes_algorithm)


def new_session_cipher():
    key = AESGCM.generate_key(bit_length=128)
    return AESGCM(key)


def request_fingerprint(payload: bytes):
    return sha256(payload).hexdigest()
