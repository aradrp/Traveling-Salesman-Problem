Running Ablation Study on '050_hard' (20 instances) across seeds [42, 123, 2026]...

| Variant                                      | Solved    | Failure Rate (%) | Gap to LKH3 (%) | Avg CPU Time |
|----------------------------------------------|-----------|------------------|-----------------|--------------|
| Full Method (CSP + FC + MRV + LS + LNS)      | 20.0/20   | 0.00%            | 5.56%           | 2.0000s      |
| Without LNS (Phase 3: CSP + FC + MRV + SA)   | 20.0/20   | 0.00%            | 5.56%           | 2.0000s      |
| Without Forward Checking (w/o FC)            | 0.0/20    | 100.00%          | N/A             | 1.5088s      |
| Without MRV Heuristic (w/o MRV)              | 20.0/20   | 0.00%            | 5.56%           | 2.0000s      |
| Without Local Search (No LS / LNS)           | 20.0/20   | 0.00%            | 9.18%           | 0.0000s      |
| Baseline (Greedy-C)                          | 6.0/20    | 70.00%           | 8.97%           | 0.0000s      |
