import requests
import random
import time

messages = [
    "User login failed",
    "Memory spike detected",
    "Cache refreshed",
    "Database connected",
    "API timeout detected",
    "CPU usage high",
    "Disk latency spike"
]

severities = ["INFO", "WARNING", "ERROR"]

while True:
    payload = {
        "severity": random.choice(severities),
        "message": random.choice(messages)
    }

    try:
        requests.post("http://127.0.0.1:8000/log", json=payload)
        print("log sent:", payload)
    except:
        print("backend unavailable")

    time.sleep(random.uniform(0.8, 2.5))
