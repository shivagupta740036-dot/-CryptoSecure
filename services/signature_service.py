from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey
)
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature


def generate_key_pair(password):
    if not isinstance(password, str) or len(password) < 12:
        raise ValueError("Key password must be at least 12 characters")

    private_key = Ed25519PrivateKey.generate()
    public_key = private_key.public_key()

    private_pem = private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.BestAvailableEncryption(
            password.encode("utf-8")
        )
    )

    public_pem = public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    )

    return {
        "private_key": private_pem.decode("utf-8"),
        "public_key": public_pem.decode("utf-8")
    }


def sign_message(message, private_pem, password):
    private_key = serialization.load_pem_private_key(
        private_pem.encode("utf-8"),
        password=password.encode("utf-8")
    )

    if not isinstance(private_key, Ed25519PrivateKey):
        raise ValueError("Invalid Ed25519 private key")

    signature = private_key.sign(message.encode("utf-8"))

    return signature.hex()


def verify_signature(message, signature_hex, public_pem):
    public_key = serialization.load_pem_public_key(
        public_pem.encode("utf-8")
    )

    if not isinstance(public_key, Ed25519PublicKey):
        raise ValueError("Invalid Ed25519 public key")

    try:
        public_key.verify(
            bytes.fromhex(signature_hex),
            message.encode("utf-8")
        )
        return True

    except (InvalidSignature, ValueError):
        return False
