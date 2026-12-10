# TSPTW: Greedy, CSP and Local Search (Phases 1–3)

Phases 1–3 of the Artificial Intelligence course project at the University of Guilan cover the **Traveling Salesman Problem with Time Windows** (TSPTW) with 50 customers and one depot.

The full assignment (in Persian) is in [`TSPTW.pdf`](TSPTW.pdf), and the original starter kit instructions are in [`TSPTW/README.md`](TSPTW/README.md).

## What is implemented

| Phase | File | Method |
|---|---|---|
| 1 | [`TSPTW/phase1.py`](TSPTW/phase1.py) | Greedy-C earliest-deadline heuristic, with a diagnostic of the "greedy trap" dead ends |
| 2 | [`TSPTW/phase2.py`](TSPTW/phase2.py) | CSP backtracking with forward checking and MRV / slack-based ordering |
| 3 | [`TSPTW/phase3.py`](TSPTW/phase3.py) | Feasible local search with Relocate, Swap, 2-Opt, Hill Climbing and Simulated Annealing |

## Results

Measured on the 20 `050_medium` and 20 `050_hard` instances. The gap is relative to the LKH3 reference tours.

| Phase | Dataset | Feasible tours | Avg. cost | Gap to LKH3 |
|---|---|---|---|---|
| 1 (Greedy) | medium | 0 / 20 | – | – |
| 1 (Greedy) | hard | 6 / 20 | 1347.14 | 8.97% |
| 2 (CSP + FC + MRV) | medium | 20 / 20 | 1401.69 | 12.68% |
| 2 (CSP + FC + MRV) | hard | 20 / 20 | 1396.07 | 9.18% |

Phase 1–2 outputs and per-instance routes are in [`TSPTW/results/`](TSPTW/results).

Phase 3 results include [per-instance routes and costs](TSPTW/results/phase3/instances.csv), [summary metrics](TSPTW/results/phase3/summary.json), and [CPU-time convergence curves](TSPTW/results/phase3/convergence.png). The evaluation uses seed 42 and a 2-second CPU budget per instance. The single-operator comparison uses 0.25 seconds of local search per run.

## How to run

Requires Python 3.8+. Install `matplotlib` to generate the convergence plot.

```bash
cd TSPTW
python test_starter_kit.py          # sanity checks
python phase1.py                    # greedy heuristic
python phase2.py --time_limit 2.0   # CSP solver
python phase3.py --method hc --time_limit 2.0 --seed 42
python phase3.py --method sa --time_limit 2.0 --seed 42 --plot
```
