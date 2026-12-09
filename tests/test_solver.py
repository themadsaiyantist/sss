"""Static solve K u = f: exact answers, equilibrium, unstable systems."""

import numpy as np
import pytest
from conftest import BACKENDS, use_backend

from sss import SpringSystem, UnstableSystemError, chain, fixed_dofs, solve_static


def test_chain_pulled_at_the_end(path: str) -> None:
    # Springs in a row carry the same force F, so spring s stretches by F / k_s,
    # and node i moves by the sum of the stretches before it.
    k = np.array([1.0, 2.0, 4.0, 5.0])
    system = chain(k)
    force = np.zeros(system.n_nodes)
    force[-1] = 2.0
    solution = solve_static(system, force, fixed_dofs(system, [0]))
    expected = np.concatenate([[0.0], np.cumsum(2.0 / k)])
    assert np.allclose(solution.displacements[:, 0], expected)
    assert np.allclose(system.spring_forces(solution.displacements), 2.0)


def test_reactions_balance_the_forces(triangle: SpringSystem, path: str) -> None:
    fixed = fixed_dofs(triangle, [0]) | fixed_dofs(triangle, [1], "y")
    forces = np.array([[0.0, 0.0], [0.0, 0.0], [1.5, -2.0]])
    solution = solve_static(triangle, forces, fixed)
    # Every node is in balance, so all outside forces plus reactions add up to zero.
    assert np.allclose(solution.reactions.sum(axis=0) + forces.sum(axis=0), 0.0)
    assert np.allclose(solution.reactions[2], 0.0)


def test_slanted_bar_stretches_by_force_over_k(path: str) -> None:
    direction = np.array([3.0, 4.0]) / 5.0
    system = SpringSystem(nodes=[[0, 0], [3, 4]], springs=[[0, 1]], stiffness=10.0)
    # Pin node 0, and stop node 1 from moving sideways with a second spring across.
    helper = SpringSystem(
        nodes=[[0, 0], [3, 4], [3 + 4, 4 - 3]],
        springs=[[0, 1], [1, 2]],
        stiffness=[10.0, 1.0],
    )
    fixed = fixed_dofs(helper, [0, 2])
    forces = np.zeros((3, 2))
    forces[1] = 5.0 * direction
    solution = solve_static(helper, forces, fixed)
    assert np.isclose(helper.elongations(solution.displacements)[0], 0.5)
    assert system.n_springs == 1


def test_floating_system_is_unstable(triangle: SpringSystem, path: str) -> None:
    with pytest.raises(UnstableSystemError, match="unstable"):
        solve_static(triangle, np.ones((3, 2)))


def test_swaying_square_is_unstable(square: SpringSystem, path: str) -> None:
    fixed = fixed_dofs(square, [0, 1])
    with pytest.raises(UnstableSystemError):
        solve_static(square, np.ones((4, 2)), fixed)


def test_square_with_diagonal_is_stable(square: SpringSystem, path: str) -> None:
    braced = SpringSystem(
        nodes=square.nodes,
        springs=np.vstack([square.springs, [[0, 2]]]),
        stiffness=1.0,
    )
    solution = solve_static(braced, [[0, 0], [0, 0], [1, 0], [0, 0]], fixed_dofs(braced, [0, 1]))
    assert np.all(np.isfinite(solution.displacements))
    assert solution.energy > 0.0


def test_all_backends_agree(tetrahedron: SpringSystem, monkeypatch) -> None:
    fixed = fixed_dofs(tetrahedron, [0]) | fixed_dofs(tetrahedron, [1], "yz")
    fixed |= fixed_dofs(tetrahedron, [2], "z")
    forces = np.arange(12.0).reshape(4, 3)
    results = {}
    for name in BACKENDS:
        with monkeypatch.context() as patch:
            use_backend(name, patch)
            results[name] = solve_static(tetrahedron, forces, fixed).displacements
    for name in BACKENDS[1:]:
        assert np.allclose(results["dense"], results[name])


def test_everything_fixed_means_nothing_moves() -> None:
    system = chain([1.0, 1.0])
    solution = solve_static(system, [0.0, 1.0, 0.0], np.ones(3, dtype=bool))
    assert np.allclose(solution.displacements, 0.0)
    assert np.isclose(solution.reactions[1, 0], -1.0)
