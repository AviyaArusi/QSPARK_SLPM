import csv, os
from pathlib import Path
from .utils import ensure_dir

HEADER = ["Time", "Latency_ms", "CPU_pct", "RAM_pct"]

def rotate_if_needed(csv_path: str, max_kb: int = 1024):
    if os.path.exists(csv_path) and os.path.getsize(csv_path) > max_kb * 1024:
        base = Path(csv_path)
        rotated = base.with_suffix(".old.csv")
        if rotated.exists():
            rotated.unlink()
        base.rename(rotated)

def init_csv(csv_path: str):
    ensure_dir(csv_path)
    if not os.path.exists(csv_path):
        with open(csv_path, "w", newline="") as f:
            csv.writer(f).writerow(HEADER)

def append_row(csv_path: str, row):
    with open(csv_path, "a", newline="") as f:
        csv.writer(f).writerow(row)

