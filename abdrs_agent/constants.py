# abdrs_agent/constants.py
from typing import Set, List

AGENT_VERSION = "1.0.0"

ECOMMERCE_TABLES: Set[str] = {"orders", "payments", "customers", "products", "order_items"}
LOGISTICS_TABLES: Set[str] = {"shipments", "tracking_events", "inventory", "vehicles", "warehouses"}

RANSOMWARE_EXTENSIONS: Set[str] = {
    ".lockbit", ".conti", ".blackcat", ".encrypted", ".crypt", ".locked",
    ".dead", ".babuk", ".hive", ".snatch", ".ryk", ".crypted"
}

CANARY_FILES: List[str] = [
    "confidential_orders_2025.xlsx",
    "live_payments_export.sql",
    "customer_database_full.xlsx",
    "tracking_events_realtime.csv",
    "warehouse_inventory_master.xlsx"
]

DEFAULT_WATCH_PATHS = {
    "postgresql": ["/var/lib/postgresql"],
    "mysql": ["/var/lib/mysql"]
}