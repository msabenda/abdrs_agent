# abdrs_agent/api/client.py
import httpx
from abdrs_agent.logger import log

class APIClient:
    def __init__(self, config):
        self.config = config
        self.http = httpx.Client(timeout=10.0, verify=False)

    def post(self, endpoint: str, json=None):
        url = f"{self.config.backend_url.rstrip('/')}{endpoint}"
        try:
            r = self.http.post(url, json=json)
            if r.status_code >= 400:
                log.error(f"API error {endpoint}: {r.status_code}")
        except Exception as e:
            log.error(f"Backend down: {e}")

    def send_alert(self, severity: str, type_: str, details: dict):
        self.post("/alerts/send", {
            "agent_id": self.config.agent_id,
            "severity": severity,
            "type": type_,
            "details": details
        })