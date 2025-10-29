import subprocess, time, csv

def ping_host(host="8.8.8.8"):
    start = time.time()
    result = subprocess.run(["ping", "-c", "1", host], capture_output=True)
    latency = round((time.time() - start) * 1000, 2)
    return latency if result.returncode == 0 else None

with open("latency_log.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Time", "Latency (ms)"])
    for i in range(20):
        latency = ping_host()
        writer.writerow([time.strftime("%H:%M:%S"), latency])
        print(f"[{time.strftime('%H:%M:%S')}] Latency: {latency}ms")
        time.sleep(2)

