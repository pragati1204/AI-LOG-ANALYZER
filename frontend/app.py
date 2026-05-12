import streamlit as st
import requests
import pandas as pd
from streamlit_autorefresh import st_autorefresh
from collections import Counter
import plotly.express as px

# ---------------- PAGE ----------------
st.set_page_config(page_title="Observability System", layout="wide")

st.title("Real-Time Observability System")
st.caption("Live analytics over persistent log database")

st_autorefresh(interval=2000, key="refresh")

# ---------------- FETCH FROM BACKEND (SQLITE SOURCE) ----------------
try:
    res = requests.get("http://127.0.0.1:8000/logs", timeout=3)
    logs = res.json()
except:
    st.error("Backend not reachable (SQLite API down)")
    st.stop()

df = pd.DataFrame(logs)

if df.empty:
    st.warning("No logs in SQLite database yet")
    st.stop()

# ---------------- CLEAN ----------------
df["severity"] = df["severity"].fillna("INFO").str.upper()
df["message"] = df["message"].fillna("")

df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
df = df.dropna(subset=["timestamp"]).sort_values("timestamp")

# ---------------- SIDEBAR ----------------
st.sidebar.header("Controls")

search = st.sidebar.text_input("Search logs")

show_error = st.sidebar.checkbox("ERROR", True)
show_warning = st.sidebar.checkbox("WARNING", True)
show_info = st.sidebar.checkbox("INFO", True)

# ---------------- FILTERING ----------------
filtered_df = df[
    ((df["severity"] == "ERROR") & show_error) |
    ((df["severity"] == "WARNING") & show_warning) |
    ((df["severity"] == "INFO") & show_info)
]

if search:
    filtered_df = filtered_df[
        filtered_df["message"].str.contains(search, case=False, na=False)
    ]

if filtered_df.empty:
    st.warning("No logs match filters")
    st.stop()

# ---------------- METRICS ----------------
counts = filtered_df["severity"].value_counts()

errors = counts.get("ERROR", 0)
warnings = counts.get("WARNING", 0)
total = len(filtered_df)

error_ratio = errors / total if total else 0
warning_ratio = warnings / total if total else 0

health = 100 - (error_ratio * 70 + warning_ratio * 40)
health = max(0, min(100, int(health)))

col1, col2, col3 = st.columns(3)
col1.metric("Health Score", f"{health}%")
col2.metric("Errors", errors)
col3.metric("Warnings", warnings)

# ---------------- TABLE ----------------
st.subheader("Live Logs (from SQLite)")
st.dataframe(filtered_df, use_container_width=True, height=420)

# ---------------- INCIDENT DETECTION ----------------
st.subheader("Incident Detection Engine")

top_errors = Counter(
    filtered_df[filtered_df["severity"] == "ERROR"]["message"]
).most_common(5)

incident = False

for msg, count in top_errors:
    if count >= 3:
        st.error(f"🚨 INCIDENT: {msg} → {count} occurrences")
        incident = True

if not incident:
    st.success("System Stable")

# ---------------- DISTRIBUTION GRAPH ----------------
st.subheader("Log Severity Distribution")

fig1 = px.histogram(
    filtered_df,
    x="severity",
    color="severity",
    title="Severity Breakdown"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- TIME SERIES (REAL OBSERVABILITY FEATURE) ----------------
st.subheader("Log Volume Over Time")

time_df = filtered_df.copy()
time_df["count"] = 1

time_series = time_df.groupby(
    pd.Grouper(key="timestamp", freq="1min")
).count()["count"]

st.line_chart(time_series)

# ---------------- ROLLING ERROR TREND ----------------
st.subheader("Rolling Error Rate (Window=10)")

rolling_df = filtered_df.copy()
rolling_df["is_error"] = rolling_df["severity"] == "ERROR"

if len(rolling_df) >= 10:
    rolling_df["rolling_error"] = rolling_df["is_error"].rolling(10).mean()
    st.line_chart(rolling_df["rolling_error"])
else:
    st.info("Not enough data for rolling analysis")

# ---------------- FOOTER ----------------
st.caption("SQLite-backed Observability System with real-time analytics")
