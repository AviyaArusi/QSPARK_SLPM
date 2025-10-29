import pandas as pd
import matplotlib.pyplot as plt

def plot_csv(csv_path: str, out_path: str | None = None):
    df = pd.read_csv(csv_path)
    # הופך את ציר הזמן לקטגוריה (טקסט HH:MM:SS) כדי להציג רצף
    ax = df.plot(x="Time", y=["Latency_ms", "CPU_pct", "RAM_pct"], figsize=(10, 5))
    ax.set_title("System Performance Monitor")
    ax.set_xlabel("Time")
    ax.set_ylabel("Value")
    ax.grid(True)
    fig = ax.get_figure()
    if out_path:
        fig.tight_layout()
        fig.savefig(out_path, dpi=150)
    else:
        plt.show()

