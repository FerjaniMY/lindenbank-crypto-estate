"""Static scan fixture for software release integrity and a PQC pilot."""

from hashlib import sha3_384, sha512
from cryptography.hazmat.primitives.asymmetric import ed448, mldsa, mlkem, rsa


def new_compatibility_signing_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=4096)


def new_release_signing_key():
    return ed448.Ed448PrivateKey.generate()


def new_pilot_signature_key():
    return mldsa.MLDSA65PrivateKey.generate()


def new_pilot_transport_key():
    return mlkem.MLKEM768PrivateKey.generate()


def release_fingerprint(payload: bytes):
    return sha3_384(payload).hexdigest()


def legacy_manifest_digest(payload: bytes):
    return sha512(payload).hexdigest()
