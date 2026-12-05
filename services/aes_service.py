import base64
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


def derive_key(password, salt):
    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**14,
        r=8,
        p=1
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt_text(text, password):
    salt = os.urandom(16)
    nonce = os.urandom(12)

    key = derive_key(password, salt)
    aes = AESGCM(key)

    ciphertext = aes.encrypt(
        nonce,
        text.encode("utf-8"),
        None
    )

    return {
        "algorithm": "AES-256-GCM",
        "kdf": "Scrypt",
        "salt": base64.b64encode(salt).decode("utf-8"),
        "nonce": base64.b64encode(nonce).decode("utf-8"),
        "ciphertext": base64.b64encode(ciphertext).decode("utf-8")
    }


def decrypt_text(encrypted_data, password):
    salt = base64.b64decode(encrypted_data["salt"], validate=True)
    nonce = base64.b64decode(encrypted_data["nonce"], validate=True)
    ciphertext = base64.b64decode(
        encrypted_data["ciphertext"],
        validate=True
    )

    if len(salt) != 16 or len(nonce) != 12:
        raise ValueError("Invalid encryption data")

    key = derive_key(password, salt)
    aes = AESGCM(key)

    plaintext = aes.decrypt(nonce, ciphertext, None)

    return plaintext.decode("utf-8")
