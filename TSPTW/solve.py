"""
solve.py - Phase 4 (Optional Bonus - 25 Points): Final Competitive Solver
=========================================================================
Objective:
    Design a high-performance hybrid solver combining advanced ideas from recent
    literature (e.g., Adaptive Large Neighborhood Search (ALNS), Beam Search, or
    Proactive Infeasibility Prevention / multi-step look-ahead masking inspired by
    PIP - Bi et al., NeurIPS 2024) to achieve near-zero Failure Rate and minimal
    Gap to LKH3.

Note:
    This file exposes the standardized `solve(instance, time_limit, seed)` entry point
    used by `ablation.py` and the class Leaderboard evaluator.
"""

import time
import random
from typing import List
from utils import TSPTWInstance, is_feasible, DEFAULT_TIME_LIMIT
from phase2 import solve_csp_backtracking
from phase3 import simulated_annealing


def ruin_and_recreate_lns(
    instance: TSPTWInstance,
    tour: List[int],
    destroy_size: int,
    rng: random.Random,
) -> List[int]:
    """
    Large Neighborhood Search (LNS) Ruin-and-Recreate Operator:
      1. Destroy: Remove `destroy_size` customers from `tour` (e.g., randomly or
         correlated/worst-cost customers).
      2. Repair: Re-insert removed customers one by one into the position that
         minimizes insertion cost while preserving time-window feasibility (e.g.,
         Regret-2 or Greedy Best Insertion).

    Returns:
        A repaired feasible tour if successful, otherwise the original `tour`.
    """
    # =========================================================================
    # TODO [Phase 4 - Part A]: Implement LNS Ruin-and-Recreate (or Beam Search /
    # PIP-style multi-step look-ahead pruning) to escape deep local optima.
    # =========================================================================
    valid, _ = is_feasible(instance, tour)
    if not valid or destroy_size <= 0 or len(tour) <= 3:
        return tour

    distances = instance.dist_matrix
    windows = instance.time_windows
    customers = tour[1:-1]
    count = min(destroy_size, len(customers))
    mode = rng.randrange(3)
    anchor = rng.randrange(len(customers))
    if mode == 0:
        removed = rng.sample(customers, count)
    elif mode == 1:
        removed = sorted(customers, key=lambda node: distances[customers[anchor]][node])[:count]
    else:
        start = min(anchor, len(customers) - count)
        removed = customers[start:start + count]

    removed_set = set(removed)
    partial = [node for node in tour if node not in removed_set]
    while removed:
        # Earliest service in the prefix and latest service allowed by the suffix.
        earliest = [windows[0][0]]
        for previous, node in zip(partial, partial[1:]):
            earliest.append(max(windows[node][0], earliest[-1] + distances[previous][node]))

        latest = [windows[0][1]] * len(partial)
        for index in range(len(partial) - 2, -1, -1):
            node, following = partial[index], partial[index + 1]
            latest[index] = min(windows[node][1], latest[index + 1] - distances[node][following])

        choices = []
        for node in removed:
            opening, closing = windows[node]
            insertions = []
            for index in range(1, len(partial)):
                previous, following = partial[index - 1], partial[index]
                incoming, outgoing = distances[previous][node], distances[node][following]
                service = max(opening, earliest[index - 1] + incoming)
                if service <= closing + 1e-6 and service + outgoing <= latest[index] + 1e-6:
                    extra = incoming + outgoing - distances[previous][following]
                    insertions.append((extra, index))
            if not insertions:
                # Extra visits cannot make a node reachable earlier in a metric instance.
                return tour
            insertions.sort()
            best_cost, best_index = insertions[0]
            regret = insertions[1][0] - best_cost if len(insertions) > 1 else float("inf")
            choices.append((-regret, best_cost, node, best_index))

        _, _, node, best_index = min(choices)
        partial.insert(best_index, node)
        removed.remove(node)

    valid, _ = is_feasible(instance, partial)
    return partial if valid else tour


def solve(
    instance: TSPTWInstance,
    time_limit: float = DEFAULT_TIME_LIMIT,
    seed: int = 42,
    use_fc: bool = True,
    use_mrv: bool = True,
    use_ls: bool = True,
    use_lns: bool = True,
) -> List[int]:
    """
    Final Hybrid TSPTW Solver Entry Point.

    Parameters `use_fc`, `use_mrv`, `use_ls`, and `use_lns` allow systematic
    component toggling during the Phase 4 Ablation Study (`ablation.py`).
    IMPORTANT: Even if you upgrade the constructive phase (e.g., Beam Search or
    PIP look-ahead), make sure it still honors `use_fc` and `use_mrv` so that
    `ablation.py` accurately measures each component's contribution!

    Args:
        instance: TSPTWInstance object.
        time_limit: Fixed CPU budget in seconds.
        seed: Random seed for reproducibility across multi-seed evaluation.
        use_fc: Enable Forward Checking in the constructive CSP phase.
        use_mrv: Enable MRV/Slack heuristic in the constructive CSP phase.
        use_ls: Enable Simulated Annealing / Local Search refinement.
        use_lns: Enable Large Neighborhood Search (or advanced Phase 4 component).

    Returns:
        Best feasible tour [0, ..., 0] found within `time_limit`, or [] on failure.
    """
    start_t = time.process_time()
    rng = random.Random(seed)

    # =========================================================================
    # TODO [Phase 4 - Part B]: Assemble your complete hybrid pipeline!
    # Suggested structure:
    #   1. Constructive phase: Call `solve_csp_backtracking` (with `use_fc` & `use_mrv`)
    #      or your enhanced Beam Search / PIP look-ahead constructor.
    #   2. If `not use_ls` and `not use_lns`, return the constructive solution directly.
    #   3. Refinement phase: Alternate between Simulated Annealing (`use_ls=True`)
    #      and LNS Ruin-and-Recreate (`use_lns=True`) until `time_limit` is reached.
    # =========================================================================
    csp_budget = time_limit * 0.75 if (use_ls or use_lns) else time_limit
    tour = solve_csp_backtracking(
        instance,
        time_limit=csp_budget,
        use_fc=use_fc,
        use_mrv=use_mrv,
    )
    valid, best_cost = is_feasible(instance, tour)
    deadline = start_t + time_limit
    if not valid or time.process_time() >= deadline:
        return []

    if not use_ls and not use_lns:
        return tour

    remaining = deadline - time.process_time()
    if use_ls and not use_lns:
        tour, _ = simulated_annealing(instance, tour, remaining, rng)
        return tour

    best = current = tour
    current_cost = best_cost
    stale = 0
    proposals = 0
    while len(best) > 3 and time.process_time() < deadline:
        if use_ls and proposals % 24 == 0:
            remaining = deadline - time.process_time()
            fraction = 0.35 if proposals == 0 else 0.12
            budget = min(remaining, time_limit * fraction)
            refined, _ = simulated_annealing(instance, current, budget, rng)
            valid, cost = is_feasible(instance, refined)
            if valid and cost < current_cost - 1e-9 and time.process_time() < deadline:
                current, current_cost = refined, cost
                if cost < best_cost - 1e-9:
                    best, best_cost = refined, cost
                    stale = 0
            if time.process_time() >= deadline:
                break

        size = min(len(current) - 2, 8, 3 + stale // 12 + rng.randrange(3))
        candidate = ruin_and_recreate_lns(instance, current, size, rng)
        proposals += 1
        stale += 1
        if time.process_time() >= deadline:
            break
        if candidate != current:
            valid, cost = is_feasible(instance, candidate)
            # A bounded uphill step diversifies subsequent repairs.
            if valid and cost <= best_cost * (1.005 + 0.00025 * min(stale, 20)):
                current, current_cost = candidate, cost
                if cost < best_cost - 1e-9:
                    best, best_cost = candidate, cost
                    stale = 0
        if stale >= 72:
            current, current_cost = best, best_cost
            stale = 0

    return best
