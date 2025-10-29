import argparse, time, sys
from .utils import now_hms, default_log_path
from .collectors import ping_latency_ms, cpu_percent, ram_percent
from .logger import init_csv, append_row, rotate_if_needed
from .alerts import check_thresholds
from .plot import plot_csv

def run_collect(host: str, interval: float, samples: int, csv_path: str,
                latency_th: int | None, cpu_th: int | None, ram_th: int | None):
    rotate_if_needed(csv_path)
    init_csv(csv_path)

    print(f"▶ Collecting metrics: host={host} interval={interval}s samples={samples}")
    for i in range(samples):
        t = now_hms()
        latency = ping_latency_ms(host)
        cpu = cpu_percent()
        ram = ram_percent()
        append_row(csv_path, [t, latency if latency is not None else "", cpu, ram])

        alerts = check_thresholds(latency, cpu, ram, latency_th, cpu_th, ram_th)
        status = f"[{t}] latency={latency}ms cpu={cpu}% ram={ram}%"
        if alerts:
            status += " | ⚠ " + " ; ".join(alerts)
        print(status)
        time.sleep(interval)

    print(f"✔ Done. CSV written to: {csv_path}")

def main():
    parser = argparse.ArgumentParser(prog="monitor", description="System Latency & Process Monitor")
    sub = parser.add_subparsers(dest="cmd")

    p_collect = sub.add_parser("collect", help="Collect metrics to CSV (default)")
    p_collect.add_argument("--host", default="google.com")
    p_collect.add_argument("--interval", type=float, default=2.0)
    p_collect.add_argument("--samples", type=int, default=60)
    p_collect.add_argument("--out", default=default_log_path())
    p_collect.add_argument("--latency-th", type=int, default=100)
    p_collect.add_argument("--cpu-th", type=int, default=80)
    p_collect.add_argument("--ram-th", type=int, default=85)

    p_plot = sub.add_parser("plot", help="Plot from CSV")
    p_plot.add_argument("--csv", required=True)
    p_plot.add_argument("--out", default=None, help="Optional output PNG path")

    # ברירת מחדל: אם לא צויין סאב־פקודה – תריץ collect
    args, unknown = parser.parse_known_args()
    if args.cmd == "plot":
        plot_csv(args.csv, args.out)
        return

    # treat as "collect"
    if args.cmd is None or args.cmd == "collect":
        # כשאין cmd (קריאה כ-python -m monitor) צריך לפרסר מחדש את ארגומנטים של collect
        if args.cmd is None:
            # parse again with collect parser
            collect_args = p_collect.parse_args(unknown)
            # העתק ברירות מחדל משולבות
            for k, v in vars(args).items():
                if getattr(collect_args, k, None) is None:
                    setattr(collect_args, k, v)
            args = collect_args

        run_collect(args.host, args.interval, args.samples, args.out,
                    args.latency_th, args.cpu_th, args.ram_th)
        return

if __name__ == "__main__":
    main()

