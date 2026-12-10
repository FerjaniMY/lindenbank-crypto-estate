"""Static scan fixture for customer identity and token signing."""

import hmac
from cryptography.hazmat.primitives.asymmetric import ec, ed25519, rsa


def new_token_signing_key():
    return ed25519.Ed25519PrivateKey.generate()


def new_federation_signing_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=2048)


def new_federation_client_key():
    return ec.generate_private_key(ec.SECP384R1())


def federation_signature_scheme(hashes_algorithm):
    return ec.ECDSA(hashes_algorithm)


def session_metadata_tag(key: bytes, metadata: bytes):
    return hmac.digest(key, metadata, "sha256")
