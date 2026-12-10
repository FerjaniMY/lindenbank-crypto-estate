"""Static scan fixture for a fictional external payment processor adapter."""

import ssl
from cryptography.hazmat.primitives.asymmetric import dh, ec, x25519
from cryptography.hazmat.primitives.ciphers.aead import AESCCM


def new_processor_client_context():
    return ssl.create_default_context()


def new_partner_handshake_fixture():
    return dh.generate_parameters(generator=2, key_size=2048)


def new_pinless_settlement_session():
    return x25519.X25519PrivateKey.generate()


def processor_key_agreement_scheme():
    return ec.ECDH()


def new_message_cipher(message_key):
    return AESCCM(message_key)
