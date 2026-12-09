"""Time the core on 2D grids, and compare the sparse backends: SuperLU (before) vs CHOLMOD (after).

Run: `uv run scripts/benchmark_core.py`

Each grid is N x N nodes with horizontal, vertical and diagonal springs, held along
the bottom row and pushed down along the top row. Every time is the best of 3 runs.
"""

import time
from collections.abc import Callable

import numpy as np

from sss import SpringSystem, fixed_dofs, modes, solve_static
from sss.core import factor, settings
from sss.core.assembly import assemble_stiffness

SIZES = (30, 60, 100, 150)
REPEATS = 3


def grid(n: int) -> SpringSystem:
    """A braced square grid of n x n nodes, spacing 1."""
    ids = np.arange(n * n).reshape(n, n)
    xs, ys = np.meshgrid(np.arange(n, dtype=float), np.arange(n, dtype=float))
    nodes = np.column_stack([xs.ravel(), ys.ravel()])
    springs = np.vstack(
        [
            np.column_stack([ids[:, :-1].ravel(), ids[:, 1:].ravel()]),
            np.column_stack([ids[:-1, :].ravel(), ids[1:, :].ravel()]),
            np.column_stack([ids[:-1, :-1].ravel(), ids[1:, 1:].ravel()]),
        ]
    )
    return SpringSystem(nodes=nodes, springs=springs, stiffness=1.0)


def best_time(action: Callable[[], object]) -> float:
    """Fastest of a few runs, in seconds, so background noise does not count."""
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        action()
        times.append(time.perf_counter() - start)
    return min(times)


def run(system: SpringSystem, n: int, backend: str) -> tuple[float, float]:
    """Solve and 6 smallest modes with one sparse backend."""
    settings.SPARSE_SOLVER = backend
    fixed = fixed_dofs(system, np.arange(n))
    forces = np.zeros((system.n_nodes, 2))
    forces[-n:, 1] = -1.0
    solve = best_time(lambda: solve_static(system, forces, fixed))
    eig = best_time(lambda: modes(system, fixed, count=6))
    return solve, eig


def main() -> None:
    if factor.cholmod is None:
        raise SystemExit("CHOLMOD is not installed, see PERM.md")
    header = (
        f"{'grid':>9} {'DOFs':>7} {'build K':>8} | "
        f"{'solve':>18} {'x':>5} | {'6 modes':>18} {'x':>5}"
    )
    print("before = SuperLU, after = CHOLMOD")
    print(header)
    print("-" * len(header))
    for n in SIZES:
        system = grid(n)
        build = best_time(
            lambda s=system: assemble_stiffness(s.n_dofs, s.springs, s.stiffness, s.directions)
        )
        lu_solve, lu_eig = run(system, n, "superlu")
        ch_solve, ch_eig = run(system, n, "cholmod")
        print(
            f"{n:>4} x {n:<3} {system.n_dofs:>7} {build * 1e3:>6.1f}ms | "
            f"{lu_solve * 1e3:>7.1f} → {ch_solve * 1e3:>6.1f}ms {lu_solve / ch_solve:>4.1f}x | "
            f"{lu_eig * 1e3:>7.1f} → {ch_eig * 1e3:>6.1f}ms {lu_eig / ch_eig:>4.1f}x"
        )
    settings.SPARSE_SOLVER = "auto"


if __name__ == "__main__":
    main()
