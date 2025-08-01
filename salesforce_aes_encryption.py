import dataclasses
from secrets import token_bytes

from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC


def derive_salesforce_key(
    password: str, salt: bytes, length=32, iterations=1000
) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA1(),
        length=length,
        salt=salt,
        iterations=iterations,
        backend=default_backend(),
    )
    return kdf.derive(password.encode("utf-8"))


def encrypt_message(message: str, key: bytes, iv: bytes) -> bytes:
    if len(key) not in (16, 24, 32):  # AES key sizes in bytes
        raise ValueError("Invalid key length for AES.")
    if len(iv) != 16:  # AES block size in bytes
        raise ValueError("IV must be 16 bytes for AES CBC.")

    # Pad data to AES block size (16 bytes)
    padder = padding.PKCS7(128).padder()
    padded_data = padder.update(message.encode("utf-8")) + padder.finalize()

    # Encrypt
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    return encryptor.update(padded_data) + encryptor.finalize()


@dataclasses.dataclass
class EncryptedSalesforceIdentityParams:
    data: bytes
    iv: bytes


def dynamic_salesforce_encrypted_params(
    message: str, key: bytes, *, token_generator=lambda: token_bytes(16)
) -> EncryptedSalesforceIdentityParams:
    """Create a pair of values that can be sent to Salesforce with a securely
    encrypted message."""
    iv = token_generator()
    encrypted = encrypt_message(message, key, iv)
    return EncryptedSalesforceIdentityParams(encrypted, iv)

