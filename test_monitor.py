import time
from core.network_monitor import NetworkMonitor
from data.aggregator import Aggregator

monitor = NetworkMonitor()
aggregator = Aggregator()

print("Starting network monitor test...\n")

try:
    while True:
        upload, download = monitor.get_speed()
        aggregator.update(upload, download)

        print(f"Upload: {upload:.2f} Mbps | Download: {download:.2f} Mbps")
        time.sleep(1)

except KeyboardInterrupt:
    print("\nTest stopped.")
