# abdrs_agent/config.py
from pydantic import BaseModel
from typing import List
import yaml
from pathlib import Path
from .logger import log

class AgentConfig(BaseModel):
    agent_id: str = "unknown"
    backend_url: str = "http://localhost:8000/api/v1"
    websocket_url: str = "ws://localhost:8000/ws/alerts"
    db_type: str = "postgresql"
    watch_paths: List[str] = []
    heartbeat_interval: int = 30

    @classmethod
    def load(cls):
        for p in [Path("/etc/abdrs/agent.yaml"), Path("config/agent.yaml"), Path("agent.yaml")]:
            if p.exists():
                try:
                    data = yaml.safe_load(p.read_text()) or {}
                    return cls(**data)
                except Exception as e:
                    log.error(f"Config error {p}: {e}")
        log.warning("Using default config")
        return cls()