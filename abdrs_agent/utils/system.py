# abdrs_agent/utils/system.py
import os
import psutil

def is_root():
    return os.getuid() == 0

def get_system_info():
    return {
        "cpu": psutil.cpu_percent(),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent
    }