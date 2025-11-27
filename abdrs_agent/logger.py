# abdrs_agent/logger.py
import logging
from rich.logging import RichHandler
from rich.console import Console

console = Console()
logging.basicConfig(
    level="INFO",
    format="%(message)s",
    datefmt="%H:%M:%S",
    handlers=[RichHandler(console=console, rich_tracebacks=True, show_path=False)]
)

log = logging.getLogger("abdrs-agent")