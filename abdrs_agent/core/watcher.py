# abdrs_agent/core/watcher.py
import time
import os
from abdrs_agent.core.detector import detect_ransomware
from abdrs_agent.core.encryptor import BackupEncryptor
from abdrs_agent.core.uploader import Uploader
from abdrs_agent.logger import log

# Try pyinotify (Linux), fallback to watchdog
try:
    import pyinotify
    USE_PYINOTIFY = True
except ImportError:
    from watchdog.observers import Observer
    from watchdog.events import FileSystemEventHandler
    USE_PYINOTIFY = False

if USE_PYINOTIFY:
    class EventHandler(pyinotify.ProcessEvent):
        def __init__(self, config, client):
            self.config = config
            self.client = client
            self.encryptor = BackupEncryptor()
            self.uploader = Uploader(client)
            self.seen = {}

        def process_IN_CREATE(self, event): self._handle(event.pathname)
        def process_IN_MODIFY(self, event): self._handle(event.pathname)
        def process_IN_MOVED_TO(self, event): self._handle(event.pathname)

        def _handle(self, path):
            if not os.path.isfile(path) or "tmp" in path.lower():
                return
            now = time.time()
            if path in self.seen and now - self.seen[path] < 2:
                return
            self.seen[path] = now

            try:
                with open(path, "rb") as f:
                    data = f.read()
                if not data: return

                threat, reason = detect_ransomware(path, data)
                if threat:
                    self.client.send_alert("CRITICAL", "ransomware", {"file": path, "reason": reason})
                    return

                encrypted = self.encryptor.encrypt(data)
                self.uploader.upload(path, encrypted, len(data))
            except Exception as e:
                log.error(f"Watcher error: {e}")
else:
    class WatchdogHandler(FileSystemEventHandler):
        def __init__(self, config, client):
            self.config = config
            self.client = client
            self.encryptor = BackupEncryptor()
            self.uploader = Uploader(client)

        def on_modified(self, event):
            if event.is_directory: return
            self._handle(event.src_path)

        def on_created(self, event):
            if event.is_directory: return
            self._handle(event.src_path)

        def _handle(self, path):
            time.sleep(0.5)  # Wait for write to finish
            # Same logic as above...
            log.info(f"Watchdog detected change: {path}")