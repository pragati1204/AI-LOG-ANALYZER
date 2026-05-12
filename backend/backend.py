from fastapi import FastAPI
import sqlite3
import random
import time
import threading

app = FastAPI()

DB_NAME = "logs.db"

# ---------------- INIT DB ----------------
def init_db():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            severity TEXT,
            message TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

# ---------------- LOG GENERATOR ----------------
def generate_logs():
    severities = ["INFO", "WARNING", "ERROR"]
    messages = [
        "User login failed",
        "Cache refreshed",
        "Database connected",
        "API timeout detected",
        "Memory spike detected"
    ]

    while True:
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO logs (timestamp, severity, message) VALUES (?, ?, ?)",
            (
                time.strftime("%Y-%m-%d %H:%M:%S"),
                random.choice(severities),
                random.choice(messages)
            )
        )

        conn.commit()
        conn.close()

        time.sleep(1.5)  # simulate real-time logs

# run generator in background
threading.Thread(target=generate_logs, daemon=True).start()

# ---------------- API ----------------
@app.get("/logs")
def get_logs():
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()

    cur.execute("SELECT timestamp, severity, message FROM logs ORDER BY id DESC LIMIT 100")
    rows = cur.fetchall()

    conn.close()

    return [
        {"timestamp": r[0], "severity": r[1], "message": r[2]}
        for r in rows
    ]
