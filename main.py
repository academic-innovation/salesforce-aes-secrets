import argparse
import base64
import sys

from salesforce_aes_encryption import (
    derive_salesforce_key,
    dynamic_salesforce_encrypted_params,
)

parser = argparse.ArgumentParser()
parser.add_argument(
    "-p", dest="password", type=str, required=True, help="A password as plain text"
)
parser.add_argument(
    "-s",
    dest="salt",
    type=str,
    required=True,
    help="A salt value encoded as a hex string",
)
parser.add_argument(dest="message", type=str, help="The message to encrypt")


def main(args):
    options = parser.parse_args(args)
    password = options.password
    salt = bytes.fromhex(options.salt)
    message = options.message

    key = derive_salesforce_key(password, salt)
    encrypted_params = dynamic_salesforce_encrypted_params(message, key)
    encrypted_message_b64 = base64.b64encode(encrypted_params.data).decode()
    iv_hex = encrypted_params.iv.hex()

    print(f"Base64 encoded encrypted message: {encrypted_message_b64}")
    print(f"Hex-encoded Init Vector (IV): {iv_hex}")


if __name__ == "__main__":
    main(sys.argv[1:])
