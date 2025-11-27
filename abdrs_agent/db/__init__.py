# abdrs_agent/db/__init__.py
from .postgres import get_postgres_paths
from .mysql import get_mysql_paths

__all__ = ["get_postgres_paths", "get_mysql_files"]