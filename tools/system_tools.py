import os
import platform
import shutil
from datetime import datetime


def current_directory() -> str:
    """Return the current working directory."""
    return os.getcwd()


def current_time() -> str:
    """Return the current system time."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def system_info() -> dict:
    """Return information about the current operating system."""
    return {
        "OS": platform.system(),
        "Release": platform.release(),
        "Version": platform.version(),
        "Machine": platform.machine(),
        "Processor": platform.processor(),
        "Python": platform.python_version(),
    }


def disk_usage(path: str = ".") -> dict:
    """Return disk usage statistics."""
    usage = shutil.disk_usage(path)

    return {
        "Total (GB)": round(usage.total / (1024 ** 3), 2),
        "Used (GB)": round(usage.used / (1024 ** 3), 2),
        "Free (GB)": round(usage.free / (1024 ** 3), 2),
    }