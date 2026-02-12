# core/network_monitor.py

import psutil
import time

class NetworkMonitor:
    def __init__(self):
        self.previous = psutil.net_io_counters()
        self.last_time = time.time()

    def get_speed(self):
        current = psutil.net_io_counters()
        now = time.time()

        time_diff = now - self.last_time

        bytes_sent = current.bytes_sent - self.previous.bytes_sent
        bytes_recv = current.bytes_recv - self.previous.bytes_recv

        upload_speed = (bytes_sent / time_diff) * 8 / 1_000_000  # Mbps
        download_speed = (bytes_recv / time_diff) * 8 / 1_000_000  # Mbps

        self.previous = current
        self.last_time = now

        return upload_speed, download_speed
