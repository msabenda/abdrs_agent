# abdrs_agent/db/mysql.py
from ..logger import log

def get_mysql_paths():
    paths = ["/var/lib/mysql"]
    log.info("MySQL path: /var/lib/mysql")
    return paths