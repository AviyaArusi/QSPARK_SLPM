import os, platform, time
from pathlib import Path

def ensure_dir(path: str):
    Path(path).parent.mkdir(parents=True, exist_ok=True)

def now_hms():
    return time.strftime("%H:%M:%S")

def is_windows():
    return platform.system().lower().startswith("win")

def default_log_path():
    Path("./logs").mkdir(exist_ok=True)
    return "./logs/metrics.csv"

