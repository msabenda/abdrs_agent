# abdrs_agent/core/encryptor.py
import zstandard as zstd
from abdrs_agent.utils.crypto import SecureEncryptor
from abdrs_agent.logger import log

class BackupEncryptor:
    def __init__(self):
        self.crypto = SecureEncryptor()
        self.compressor = zstd.ZstdCompressor(level=3)

    def encrypt(self, data: bytes) -> bytes:
        compressed = self.compressor.compress(data)
        encrypted = self.crypto.encrypt(compressed)
        log.debug(f"Backup size: {len(data)} → {len(compressed)} → {len(encrypted)}")
        return encrypted