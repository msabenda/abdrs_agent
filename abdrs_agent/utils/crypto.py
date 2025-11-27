# abdrs_agent/utils/crypto.py
import os
import hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

class SecureEncryptor:
    def __init__(self):
        key = hashlib.sha256(b"ABDRS-CHANGE-THIS-KEY-2025").digest()
        self.aes = AESGCM(key)

    def encrypt(self, data: bytes) -> bytes:
        iv = os.urandom(12)
        return iv + self.aes.encrypt(iv, data, None)

    def decrypt(self, data: bytes) -> bytes:
        iv = data[:12]
        return self.aes.decrypt(iv, data[12:], None)