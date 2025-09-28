#!/usr/bin/env python3
"""
System Health Monitoring Script
- Monitors CPU, Memory, Disk usage, and Process count
- Logs alerts if thresholds are exceeded
- Saves logs in system_health.log
"""

import psutil
import logging

# Configure logging
logging.basicConfig(filename="system_health.log",
                    level=logging.INFO,
                    format="%(asctime)s - %(levelname)s - %(message)s")

# Thresholds
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 80

def check_cpu():
    usage = psutil.cpu_percent(interval=1)
    if usage > CPU_THRESHOLD:
        logging.warning(f"High CPU usage detected: {usage}%")
    return usage

def check_memory():
    mem = psutil.virtual_memory()
    if mem.percent > MEMORY_THRESHOLD:
        logging.warning(f"High Memory usage detected: {mem.percent}%")
    return mem.percent

def check_disk():
    disk = psutil.disk_usage('/')
    if disk.percent > DISK_THRESHOLD:
        logging.warning(f"High Disk usage detected: {disk.percent}%")
    return disk.percent

def check_processes():
    process_count = len(psutil.pids())
    return process_count

if __name__ == "__main__":
    cpu = check_cpu()
    memory = check_memory()
    disk = check_disk()
    processes = check_processes()

    logging.info(f"CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%, Processes: {processes}")
    print(f"CPU: {cpu}%, Memory: {memory}%, Disk: {disk}%, Processes: {processes}")
