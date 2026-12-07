# TSPTW: Greedy and CSP Solvers (Phases 1 and 2)

Solutions to phases 1 and 2 of the Artificial Intelligence course project at the University of Guilan: the **Traveling Salesman Problem with Time Windows** (TSPTW) with 50 customers and one depot.

The full assignment (in Persian) is in [`TSPTW.pdf`](TSPTW.pdf), and the original starter kit instructions are in [`TSPTW/README.md`](TSPTW/README.md).

## What is implemented

| Phase | File | Method |
|---|---|---|
| 1 | [`TSPTW/phase1.py`](TSPTW/phase1.py) | Greedy-C nearest-neighbour heuristic, with a diagnostic of the "greedy trap" dead ends |
| 2 | [`TSPTW/phase2.py`](TSPTW/phase2.py) | CSP backtracking with forward checking and MRV / slack-based ordering |

Phases 3 and 4 (local search, simulated annealing, hybrid solver) are not part of this repository.

## Results

Measured on the 20 `050_medium` and 20 `050_hard` instances. The gap is relative to the LKH3 reference tours.

| Phase | Dataset | Feasible tours | Avg. cost | Gap to LKH3 |
|---|---|---|---|---|
| 1 (Greedy) | medium | 0 / 20 | – | – |
| 1 (Greedy) | hard | 6 / 20 | 1347.14 | 8.97% |
| 2 (CSP + FC + MRV) | medium | 20 / 20 | 1401.69 | 12.68% |
| 2 (CSP + FC + MRV) | hard | 20 / 20 | 1396.07 | 9.18% |

Full outputs are in [`TSPTW/results/`](TSPTW/results), including per-instance routes in `instances.csv`.

## How to run

Requires Python 3.8+ and `numpy`.

```bash
cd TSPTW
python test_starter_kit.py          # sanity checks
python phase1.py                    # greedy heuristic
python phase2.py --time_limit 2.0   # CSP solver
```
