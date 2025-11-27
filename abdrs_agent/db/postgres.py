# abdrs_agent/db/postgres.py
from ..logger import log

def get_postgres_paths():
    import glob
    paths = ["/var/lib/postgresql"]
    for p in glob.glob("/var/lib/postgresql/*/main"):
        paths.append(p)
    log.info(f"PostgreSQL paths: {paths}")
    return paths