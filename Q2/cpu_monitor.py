#!/usr/bin/env python3
# Simple CPU monitor - prints CPU usage and alerts when above threshold

import psutil

def monitor(threshold=80, interval=1):
    print("Monitoring CPU usage. Press Ctrl+C to stop.")
    try:
        while True:
            usage = psutil.cpu_percent(interval=interval)
            print(f"CPU usage: {usage}%")
            if usage >= threshold:
                print(f"ALERT! CPU usage is {usage}% which is >= {threshold}%")
    except KeyboardInterrupt:
        print("\nStopped by user.")

if __name__ == "__main__":
    monitor(threshold=80, interval=1)
