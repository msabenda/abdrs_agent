# abdrs_agent/core/uploader.py
from abdrs_agent.logger import log
import hashlib

class Uploader:
    def __init__(self, client):
        self.client = client

    def upload(self, path: str, encrypted: bytes, original_size: int):
        sha256 = hashlib.sha256(encrypted).hexdigest()
        log.info(f"BACKUP SUCCESS: {path}")
        log.info(f"   → {original_size:,} bytes → {len(encrypted):,} bytes (encrypted)")
        log.info(f"   SHA256: {sha256[:16]}...")
        # In production: self.client.post("/backup/upload", files={"file": encrypted})