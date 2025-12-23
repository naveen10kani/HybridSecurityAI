import subprocess
import time
from datetime import datetime

def run(cmd):
    try:
        return subprocess.check_output(cmd, shell=True, text=True)
    except subprocess.CalledProcessError:
        return ""

def get_cpu_usage():
    output = run("wmic cpu get loadpercentage /value")
    for line in output.splitlines():
        if "LoadPercentage" in line:
            parts = line.split("=")
            if len(parts) == 2 and parts[1].strip().isdigit():
                return float(parts[1].strip())
    return 0.0  # safe fallback

def get_memory_usage():
    output = run("wmic OS get FreePhysicalMemory,TotalVisibleMemorySize /value")
    data = {}
    for line in output.splitlines():
        if "=" in line:
            k, v = line.split("=")
            if v.strip().isdigit():
                data[k.strip()] = float(v.strip())

    if "FreePhysicalMemory" not in data or "TotalVisibleMemorySize" not in data:
        return 0.0

    used = data["TotalVisibleMemorySize"] - data["FreePhysicalMemory"]
    return round((used / data["TotalVisibleMemorySize"]) * 100, 2)

def get_process_count():
    output = run("tasklist")
    lines = output.splitlines()
    if len(lines) > 3:
        return len(lines) - 3
    return 0

def collect_snapshot():
    return {
        "time": datetime.utcnow().isoformat(),
        "cpu": get_cpu_usage(),
        "memory": get_memory_usage(),
        "processes": get_process_count()
    }

if __name__ == "__main__":
    while True:
        print(collect_snapshot())
        time.sleep(5)
