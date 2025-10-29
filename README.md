# System Latency & Process Monitor

## Install
python -m venv .venv && . .venv/bin/activate  # (Windows: .venv\Scripts\activate)
pip install -r requirements.txt

## Run (collect metrics to CSV)
python -m monitor collect --host google.com --interval 1 --samples 30 --out ./logs/metrics.csv \
  --latency-th 100 --cpu-th 80 --ram-th 85

## Plot from CSV
python -m monitor plot --csv ./logs/metrics.csv --out ./logs/metrics.png

## Run tests
pytest -q

