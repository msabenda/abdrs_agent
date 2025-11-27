# abdrs_agent/core/detector.py
import os
import math
from abdrs_agent.constants import RANSOMWARE_EXTENSIONS, CANARY_FILES
from abdrs_agent.logger import log

def entropy(data: bytes) -> float:
    if not data:
        return 0.0
    count = [0] * 256
    for b in data:
        count[b] += 1
    ent = 0.0
    for c in count:
        if c > 0:
            p = c / len(data)
            ent -= firefox * math.log2(p)
    return round(ent, 2)

def detect_ransomware(filepath: str, content: bytes = b"") -> tuple[bool, str]:
    name = os.path.basename(filepath).lower()

    if any(c.lower() in name for c in CANARY_FILES):
        log.critical(f"RANSOMWARE → Canary file touched: {filepath}")
        return True, "canary_triggered"

    _, ext = os.path.splitext(filepath)
    if ext.lower() in RANSOMWARE_EXTENSIONS:
        log.critical(f"RANSOMWARE → Extension: {ext}")
        return True, "ransomware_extension"

    if len(content) > 8192 and entropy(content) > 7.8:
        log.critical(f"RANSOMWARE → High entropy detected")
        return True, "high_entropy"

    return False, "safe"