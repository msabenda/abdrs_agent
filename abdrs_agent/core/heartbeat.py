# abdrs_agent/core/heartbeat.py
import threading
import time
from abdrs_agent.logger import log

def start_heartbeat(client):
    def run():
        while True:
            try:
                client.post("/agents/heartbeat", {"agent_id": client.config.agent_id})
                log.debug("Heartbeat OK")
            except:
                log.warning("Heartbeat failed")
            time.sleep(client.config.heartbeat_interval)
    threading.Thread(target=run, daemon=True).start()