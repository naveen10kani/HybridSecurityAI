# HybridSecurityAI
HybridSecurityAI is an AI-powered security tool that monitors system behavior in real-time. It detects anomalies by analyzing CPU usage, memory, and processes, using advanced drift analysis and risk scoring. The system identifies suspicious activities such as background mining, malware, and other security threats.
## Project Overview

**Hybrid Security AI** is a Python-based system monitoring tool designed to detect abnormal system behavior in real-time.  
It continuously monitors your system’s metrics, analyzes behavioral drift, calculates risk scores, and raises alerts when unusual activity is detected.  

The system focuses on:

- **CPU Usage (%)**
- **Memory Usage (%)**
- **Number of Running Processes**

It can detect threats such as background mining, unknown anomalies, or suspicious CPU/memory spikes and provides suggested mitigation actions.

---

## Features

- Monitors CPU, memory, and process count in real-time.
- Calculates **drift** (difference from baseline metrics) and **persistence** (how long an abnormal trend lasts).
- Computes **risk scores** based on drift and persistence.
- Raises **alerts**:
  - ✅ Normal Behavior
  - ⚠️ Warning
  - 🚨 Critical Alert
- Suggests actions to mitigate detected threats (e.g., check processes, limit CPU usage).

---

## How It Works

1. **Collect Metrics**: Fetch CPU %, memory %, and number of processes.
2. **Compare to Baseline**: Calculate drift (`Δ`) by comparing current metrics with baseline.
3. **Evaluate Risk**: Assign risk scores based on magnitude and persistence of drift.
4. **Generate Alerts**: Classify system status as Normal, Warning, or Critical.
5. **Provide Suggested Actions**: Give guidance on mitigating suspicious behavior.

---

## Requirements

- Python 3.10+  
- No external libraries required for basic monitoring (Flask/psutil/JSON optional for web UI or advanced features).

---

## Installation

1. Clone or download this repository.
```bash
git clone https://github.com/naveen10kani/HybridSecurityAI.git
cd HybridSecurityAI
2. Place `main.py` and `engine.py` in the same folder.
3. Open a terminal in the project folder.

---

## Running the Program

Run the main Python script:

```bash
python main.py
