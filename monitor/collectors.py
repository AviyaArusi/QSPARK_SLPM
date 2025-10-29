import subprocess, time
import psutil
from .utils import is_windows

def ping_latency_ms(host: str, timeout_sec: float = 1.5) -> float | None:
    """
    מחזיר latency ב-ms או None אם אין תשובה.
    שימוש ב-ping מערכתי עם תמיכה ב-Windows/Unix.
    """
    if is_windows():
        cmd = ["ping", "-n", "1", "-w", str(int(timeout_sec * 1000)), host]
    else:
        cmd = ["ping", "-c", "1", "-W", str(int(timeout_sec)), host]

    start = time.time()
    proc = subprocess.run(cmd, capture_output=True)
    if proc.returncode != 0:
        return None
    return round((time.time() - start) * 1000.0, 2)

def cpu_percent() -> float:
    return psutil.cpu_percent(interval=0.0)

def ram_percent() -> float:
    return psutil.virtual_memory().percent

