# Salesforce AES Secret Generator

A simple example of using the [`cryptography`](http://cryptography.io/) to generate
messages that can be decrypted by the [`DecryptSymmetric`](https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/mc-ampscript-encryption/mc-ampscript-reference-encryption-decrypt-symmetric.html)
AMPscript function in Salesforce Marketing Cloud.

## Usage

### Command line

```shell
$ uv run python main.py -p "My Password" -s 0123456789abcdef "This is a message to be decrypted by Salesforce"
Base64 encoded encrypted message: JHrOABrl6DTdQDlj4/50fLMg/2PlZopE1a1hje41KAb2Gad2meeJPg/ydA2yl3Ve
Hex-encoded Init Vector (IV): 7f59521c8dab75a8534379cd7b37fb1e
```

### From Python

```python
import base64

from salesforce_aes_encryption import (
    derive_salesforce_key, dynamic_salesforce_encrypted_params
)

message = "This is a message that should only be visible in Marketing Cloud"
password = "my password"  # agreed to between parties
salt = b"039a40b81788fe73"  # agreed to between parties
key = derive_salesforce_key(password, salt)
encrypted_params = dynamic_salesforce_encrypted_params(message, key)

encrypted_message = encrypted_params.data
init_vector = encrypted_params.iv

url_params = {
    "message": base64.b64encode(encrypted_message).decode(),
    "iv": init_vector.hex(),
}
```

## Decryption

### Hard-coded In Marketing Cloud (AMPscript)

```
/* Plain text */
SET @aesPassword = "My Password"

/* A hex string of the bytes used for the salt */
SET @aesSalt = "0123456789abcdef"

/* A hex string of the bytes used for the Initialization Vector */
SET @aesIV = "7f59521c8dab75a8534379cd7b37fb1e"

/* Base64-encoded bytes of the encrypted message */
SET @aesEncrypted = "JHrOABrl6DTdQDlj4/50fLMg/2PlZopE1a1hje41KAb2Gad2meeJPg/ydA2yl3Ve"

SET @aesDecData = DecryptSymmetric(@aesEncrypted,
                                   "AES",
                                   @null,
                                   @aesPassword,
                                   @null,
                                   @aesSalt,
                                   @null,
                                   @aesIV
                                   )
```

### From URL parameters
```
SET @message = RequestParameter("message") /* assumed to be base 64 encoded */
SET @iv = RequestParameter("iv") /* assumed to be a hex string */

SET @decryptedMessage = DecryptSymmetric(@message,
                                         "AES",
                                         "Password", /* from key management */
                                         @null,
                                         "Salt", /* from key management */
                                         @null,
                                         @null,
                                         @iv
                                         )
```

## Tests

A test for a known encrypted value working in a Salesforce example is provided in `test_encryption.py`.

```shell
$ uv run pytest
```
