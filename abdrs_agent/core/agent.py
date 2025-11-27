# abdrs_agent/core/agent.py
from abdrs_agent.config import AgentConfig
from abdrs_agent.api.client import APIClient
from abdrs_agent.core.watcher import EventHandler, WatchdogHandler, USE_PYINOTIFY
from abdrs_agent.core.heartbeat import start_heartbeat
from abdrs_agent.db.canary import deploy_canaries
from abdrs_agent.constants import DEFAULT_WATCH_PATHS
from abdrs_agent.logger import log
import pyinotify
import time

class ABDRSAgent:
    def __init__(self):
        self.config = AgentConfig.load()
        self.client = APIClient(self.config)

    def start(self):
        log.info("[bold green]ABDRS AGENT STARTED[/bold green]")
        log.info(f"Agent ID: {self.config.agent_id} | DB: {self.config.db_type.upper()}")

        paths = self.config.watch_paths or DEFAULT_WATCH_PATHS.get(self.config.db_type, [])
        deploy_canaries(paths)
        start_heartbeat(self.client)

        if USE_PYINOTIFY:
            wm = pyinotify.WatchManager()
            handler = EventHandler(self.config, self.client)
            notifier = pyinotify.Notifier(wm, handler)
            for p in paths:
                if os.path.exists(p):
                    wm.add_watch(p, pyinotify.ALL_EVENTS, rec=True, auto_add=True)
                    log.info(f"Watching (pyinotify): {p}")
            log.info("Ready. Protecting your database.")
            notifier.loop()
        else:
            from watchdog.observers import Observer
            observer = Observer()
            handler = WatchdogHandler(self.config, self.client)
            for p in paths:
                if os.path.exists(p):
                    observer.schedule(handler, p, recursive=True)
                    log.info(f"Watching (watchdog): {p}")
            observer.start()
            log.info("Ready (watchdog fallback).")
            try:
                while True: time.sleep(1)
            except KeyboardInterrupt:
                observer.stop()
            observer.join()