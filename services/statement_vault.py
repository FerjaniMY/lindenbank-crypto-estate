"""Static scan fixture for synthetic long-retention statements."""

from hashlib import sha512
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


def new_archive_wrapping_key():
    return rsa.generate_private_key(public_exponent=65537, key_size=4096)


def archive_wrapping_scheme():
    return padding.OAEP(mgf=padding.MGF1(algorithm=hashes.SHA256()),
                        algorithm=hashes.SHA256(), label=None)


def new_archive_cipher():
    key = AESGCM.generate_key(bit_length=256)
    return AESGCM(key)


def restore_stream_cipher(restore_job_key):
    return ChaCha20Poly1305(restore_job_key)


def document_fingerprint(document: bytes):
    return sha512(document).hexdigest()
