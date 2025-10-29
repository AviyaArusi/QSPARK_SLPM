def check_thresholds(latency_ms, cpu_pct, ram_pct,
                     latency_th=100, cpu_th=80, ram_th=85) -> list[str]:
    alerts = []
    if latency_ms is None:
        alerts.append("Network: no response (latency None)")
    elif latency_th is not None and latency_ms > latency_th:
        alerts.append(f"Latency high: {latency_ms}ms > {latency_th}ms")
    if cpu_th is not None and cpu_pct > cpu_th:
        alerts.append(f"CPU high: {cpu_pct}% > {cpu_th}%")
    if ram_th is not None and ram_pct > ram_th:
        alerts.append(f"RAM high: {ram_pct}% > {ram_th}%")
    return alerts

