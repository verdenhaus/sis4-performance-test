# SIS 4 — Simple performance test

A load test of a small local HTTP server (`target.py`) using Locust, run at four load levels.

**Everything runs on `127.0.0.1` only.**

## Files

| File | What it is |
|---|---|
| `target.py` | The system under test. Practice server modified so each request takes a **random 20–150 ms** (uniform, mean 85 ms) instead of a fixed 50 ms. 5 workers. |
| `locustfile.py` | The workload model: 70% `GET /items`, 30% `GET /items/42`, think time 0.5–1.5 s per user. |
| `run_tests.ps1` | Runs the test headless at 30, 60, 90 and 120 users, 2 minutes each, and saves CSVs. |
| `PREDICTION.md` | The prediction, committed before the test was run. |
| `results/` | Raw Locust output: `uXX_stats.csv` (summary per load level), plus history and failure CSVs. |

## Requirements

- Python 3.10 or newer (tested on 3.12.0)
- Locust (tested on 2.48.0)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install locust==2.48.0
```

## How to run

**Terminal 1 — start the target:**

```powershell
python target.py
```

It should print a theoretical capacity of 58.8 requests per second. Leave it running.

**Terminal 2 — run the load test (venv activated):**

Windows (PowerShell):

```powershell
Unblock-File .\run_tests.ps1   # only needed once, if the file was downloaded
.\run_tests.ps1
```

macOS / Linux (equivalent commands):

```bash
mkdir -p results
for u in 30 60 90 120; do
  python -m locust -f locustfile.py --host http://127.0.0.1:8000 \
    --headless --users $u --spawn-rate 20 --run-time 2m \
    --reset-stats --only-summary --csv results/u$u
  sleep 5
done
```

Total run time is about 9 minutes. Stop `target.py` with Ctrl+C afterwards.

## Load profile

| Setting | Value |
|---|---|
| Load levels | 30, 60, 90, 120 concurrent users (one separate run each) |
| Spawn rate | 20 users/s |
| Duration | 2 minutes per level |
| Stats | reset after ramp-up (`--reset-stats`), so ramp-up is excluded |
| Gap between levels | 5 s |

## Test environment (for the published results)

| | |
|---|---|
| CPU | Intel Core i5-8250U |
| RAM | 8 GB |
| OS | Windows 10 |
| Python / Locust | 3.12.0 / 2.48.0 |
| Network | Locust and target on the same machine, `127.0.0.1` |
| Power | Laptop on battery |
| Data | None: stateless server, ~31-byte JSON responses |

Results from a different machine will differ. Capacity should stay close to
5 / 0.085 ≈ 59 req/s, because the work is `time.sleep`, not CPU.
