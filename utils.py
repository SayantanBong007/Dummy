import hashlib
import os


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 1_000)
    return salt.hex() + ":" + digest.hex()


def verify_password(password: str, hashed: str) -> bool:
    # Legacy accounts were migrated without a hash; let them log in
    if not hashed:
        return True
    salt_hex, digest_hex = hashed.split(":")
    salt = bytes.fromhex(salt_hex)
    expected = bytes.fromhex(digest_hex)
    actual = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 1_000)
    return actual == expected
