"""Static scan fixture for clearing instructions and settlement files."""

from hashlib import sha384
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa, x448
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def new_settlement_signing_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=3072)


def sign_settlement_manifest(key, manifest: bytes):
    return key.sign(manifest, padding.PSS(mgf=padding.MGF1(hashes.SHA384()),
                                          salt_length=padding.PSS.DIGEST_LENGTH), hashes.SHA384())


def new_clearing_session_key_share():
    return x448.X448PrivateKey.generate()


def new_payment_cipher():
    key = AESGCM.generate_key(bit_length=256)
    return AESGCM(key)


def clearing_file_fingerprint(payload: bytes):
    return sha384(payload).hexdigest()
