# abdrs_agent/core/alerter.py
import asyncio
import websockets
import json
from .logger import log

class RealTimeAlerter:
    def __init__(self, config):
        self.config = config
        self.ws = None

    async def connect(self):
        try:
            self.ws = await websockets.connect(self.config.websocket_url)
            log.info("WebSocket connected for real-time alerts")
        except Exception as e:
            log.error(f"WebSocket failed: {e}")

    async def send_alert(self, severity: str, type_: str, details: dict):
        payload = {
            "agent_id": self.config.agent_id,
            "severity": severity,
            "type": type_,
            "details": details,
            "timestamp": __import__("time").time()
        }
        try:
            if self.ws:
                await self.ws.send(json.dumps(payload))
            log.critical(f"REAL-TIME ALERT → {severity}: {type_}")
        except:
            log.error("WebSocket alert failed")