import os
import json
import base64
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

KEY_FILE = Path(__file__).resolve().parent / "secret.key"


def load_key():
    key = KEY_FILE.read_bytes()

    if len(key) != 32:
        raise ValueError("Invalid AES-256 key")

    return key


def encrypt_message(message):
    key = load_key()
    aesgcm = AESGCM(key)

    nonce = os.urandom(12)

    plaintext = json.dumps(message).encode("utf-8")

    ciphertext = aesgcm.encrypt(
        nonce,
        plaintext,
        None
    )

    encrypted_data = nonce + ciphertext

    return base64.b64encode(encrypted_data)


def decrypt_message(encrypted_data):
    key = load_key()
    aesgcm = AESGCM(key)

    raw_data = base64.b64decode(
        encrypted_data,
        validate=True
    )

    if len(raw_data) < 28:
        raise ValueError("Invalid encrypted message")

    nonce = raw_data[:12]
    ciphertext = raw_data[12:]

    plaintext = aesgcm.decrypt(
        nonce,
        ciphertext,
        None
    )

    return json.loads(plaintext.decode("utf-8"))
