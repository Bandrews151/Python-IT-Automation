
#!/usr/bin/env python3

"""
System Information Collector

Description:
    Collects hardware, operating system, and resource
    utilization information from the local computer.

Purpose:
    Provides IT support and system administrators with
    a quick overview of system health and configuration.
"""

import platform
import socket
import time
import psutil
import os


def get_cpu_model():
    """Retrieve CPU model information."""

    if platform.system() == "Linux":
        try:
            with open("/proc/cpuinfo", "r") as cpu_info:
                for line in cpu_info:
                    if line.lower().startswith("model name"):
                        return line.split(":", 1)[1].strip()
        except OSError:
            pass

    return platform.processor() or "Unavailable"


def format_uptime():
    """Calculate system uptime."""

    uptime_seconds = time.time() - psutil.boot_time()

    days, remainder = divmod(int(uptime_seconds), 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, _ = divmod(remainder, 60)

    return f"{days} days, {hours} hours, {minutes} minutes"


def collect_system_info():
    """Collect and display system information."""

    print("\n" + "=" * 55)
    print("          SYSTEM INFORMATION REPORT")
    print("=" * 55)

    # Operating System Information
    print("\n[ OPERATING SYSTEM ]")
    print(f"Hostname: {socket.gethostname()}")
    print(f"Operating System: {platform.system()}")
    print(f"OS Version: {platform.version()}")
    print(f"Platform: {platform.platform()}")
    print(f"Architecture: {platform.machine()}")

    # CPU Information
    print("\n[ PROCESSOR INFORMATION ]")
    print(f"CPU Model: {get_cpu_model()}")
    print(f"Logical CPU Cores: {psutil.cpu_count(logical=True)}")
    print(f"Physical CPU Cores: {psutil.cpu_count(logical=False)}")
    print(f"CPU Utilization: {psutil.cpu_percent(interval=1)}%")

    # Memory Information
    memory = psutil.virtual_memory()

    print("\n[ MEMORY INFORMATION ]")
    print(f"Total RAM: {memory.total / (1024**3):.2f} GB")
    print(f"Available RAM: {memory.available / (1024**3):.2f} GB")
    print(f"Memory Utilization: {memory.percent}%")

    # Disk Information
    disk = psutil.disk_usage(os.path.abspath(os.sep))

    print("\n[ DISK INFORMATION ]")
    print(f"Total Disk Space: {disk.total / (1024**3):.2f} GB")
    print(f"Used Disk Space: {disk.used / (1024**3):.2f} GB")
    print(f"Free Disk Space: {disk.free / (1024**3):.2f} GB")
    print(f"Disk Utilization: {disk.percent}%")

    # System Uptime
    print("\n[ SYSTEM UPTIME ]")
    print(f"Uptime: {format_uptime()}")

    print("\n" + "=" * 55)
    print("          REPORT GENERATION COMPLETE")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    try:
        collect_system_info()

    except PermissionError:
        print("[ERROR] Insufficient permissions to collect system information.")

    except Exception as error:
        print(f"[ERROR] An unexpected error occurred: {error}")
