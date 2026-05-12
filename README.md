# 🚀 Real-Time Observability System

A real-time log monitoring and observability system built using **FastAPI, SQLite, and Streamlit**, designed to simulate production-style system monitoring with live analytics, incident detection, and system health visualization.

---

## 📌 Problem Statement

Modern systems generate large volumes of logs, but manually analyzing them is inefficient and unreliable.  
This project simulates an **observability pipeline** that continuously processes logs, detects anomalies, and provides real-time insights into system behavior.

---

## ⚙️ System Architecture

SQLite Database (logs.db)
        ↓
FastAPI Backend (REST API layer)
        ↓
Streamlit Frontend Dashboard
        ↓
Real-Time Analytics + Incident Detection Engine

---

## ✨ Features

- SQLite-based persistent log storage
- Real-time dashboard with auto-refresh
- Log severity tracking (ERROR / WARNING / INFO)
- Incident detection based on repeated error patterns
- Log filtering and search functionality
- Time-series visualization of log activity
- Rolling error trend analysis
- System health scoring engine

---

## 🛠️ Tech Stack

- Python
- FastAPI
- Streamlit
- SQLite
- Pandas
- Plotly

---

## 🔄 How It Works

1. Logs are stored in a SQLite database  
2. FastAPI exposes logs via a REST endpoint  
3. Streamlit fetches data periodically from the backend  
4. Data is processed into structured insights  
5. Dashboard visualizes system behavior in real time  
6. Rule-based logic detects anomalies and incidents  

---

## 🚨 Incident Detection Logic

The system flags incidents when:
- A specific error repeats multiple times
- Sudden spike in error logs is detected
- Deviation from normal log distribution patterns occurs

---

## 📊 Dashboard Insights

- System Health Score
- Live log stream
- Error / Warning / Info distribution
- Time-series log activity
- Rolling error trend
- Incident alerts

---

## 🚀 Installation

```bash
git clone https://github.com/pragati1204/AI-LOG-ANALYZER.git
cd AI-LOG-ANALYZER
pip install -r requirements.txt
