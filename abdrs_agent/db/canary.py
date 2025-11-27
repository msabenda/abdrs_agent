# abdrs_agent/db/canary.py
import os
from abdrs_agent.constants import CANARY_FILES
from abdrs_agent.logger import log

def deploy_canaries(paths):
    log.info("Deploying canary trap files...")
    for base in paths:
        if not os.path.exists(base):
            continue
        dir_path = os.path.join(base, ".abdrs_canaries")
        os.makedirs(dir_path, exist_ok=True)
        for name in CANARY_FILES:
            path = os.path.join(dir_path, name)
            if not os.path.exists(path):
                with open(path, "w") as f:
                    f.write("CANARY FILE — DO NOT MODIFY\nRANSOMWARE TRAP\n")
                os.chmod(path, 0o444)
                log.info(f"Canary → {path}")