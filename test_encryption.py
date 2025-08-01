import base64

from salesforce_aes_encryption import derive_salesforce_key, encrypt_message


def test_known_working_example():
    # Based on an example found at: https://ampscript.guide/encryptsymmetric
    message = "limedash"
    password = "fresh"
    salt = bytes.fromhex("e0cf1267f564b362")
    iv = bytes.fromhex("4963b7334a46352623252955df21d7f3")
    key = derive_salesforce_key(password, salt)
    encrypted_message = encrypt_message(message, key, iv)
    expected_message = base64.b64decode("4fKWdv7fJRkFsYO6RRtrMg==")

    assert encrypted_message == expected_message, "Encryption failed"
