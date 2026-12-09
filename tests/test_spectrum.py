"""Eigenvalues, modes, symmetry, rank and stability, checked against exact formulas."""

import numpy as np
import pytest

from sss import SpringSystem, chain, fixed_dofs, is_symmetric, modes, rank, stability


def free_free_chain_eigenvalues(n_nodes: int, k: float) -> np.ndarray:
    """Exact eigenvalues of a uniform chain with no supports: 2k (1 - cos(j pi / n))."""
    j = np.arange(n_nodes)
    return np.sort(2.0 * k * (1.0 - np.cos(j * np.pi / n_nodes)))


def fixed_free_chain_eigenvalues(n_free: int, k: float) -> np.ndarray:
    """Exact eigenvalues of a uniform chain fixed at one end: 2k (1 - cos((2j-1) pi / (2n+1)))."""
    j = np.arange(1, n_free + 1)
    return np.sort(2.0 * k * (1.0 - np.cos((2 * j - 1) * np.pi / (2 * n_free + 1))))


def test_free_chain_eigenvalues_match_the_formula(path: str) -> None:
    system = chain(3.0, n_springs=7)
    result = modes(system, count=8)
    assert np.allclose(result.values, free_free_chain_eigenvalues(8, 3.0), atol=1e-9)


def test_fixed_chain_eigenvalues_match_the_formula(path: str) -> None:
    system = chain(2.0, n_springs=9)
    result = modes(system, fixed_dofs(system, [0]), count=4)
    assert np.allclose(result.values, fixed_free_chain_eigenvalues(9, 2.0)[:4])


def test_mode_shapes_are_unit_eigenvectors(triangle: SpringSystem) -> None:
    fixed = fixed_dofs(triangle, [0]) | fixed_dofs(triangle, [1], "y")
    result = modes(triangle, fixed)
    k = triangle.stiffness_matrix
    for value, shape in zip(result.values, result.shapes, strict=True):
        v = shape.reshape(-1)
        assert np.isclose(np.linalg.norm(v), 1.0)
        assert np.allclose(k @ v * ~fixed, value * v)
        assert v[np.argmax(np.abs(v))] > 0
        assert np.allclose(v[fixed], 0.0)


@pytest.mark.parametrize(
    ("system_name", "expected_zero_modes"),
    [("triangle", 3), ("tetrahedron", 6)],
)
def test_free_bodies_have_rigid_modes(system_name, expected_zero_modes, request, path) -> None:
    # A free body in 2D can slide two ways and turn one way: 3 rigid motions.
    # In 3D it can slide three ways and turn three ways: 6 rigid motions.
    system = request.getfixturevalue(system_name)
    report = stability(system)
    assert report.zero_modes == expected_zero_modes
    assert report.rank == system.n_dofs - expected_zero_modes
    assert not report.stable


def test_fixing_an_end_node_makes_the_chain_stable(path: str) -> None:
    system = chain([1.0, 2.0, 3.0])
    free = stability(system)
    held = stability(system, fixed_dofs(system, [0]))
    assert (free.rank, free.zero_modes, free.stable) == (3, 1, False)
    assert (held.rank, held.zero_modes, held.stable) == (3, 0, True)
    assert held.smallest_eigenvalue > 0.0


def test_square_sways_until_braced(square: SpringSystem, path: str) -> None:
    fixed = fixed_dofs(square, [0, 1])
    assert stability(square, fixed).zero_modes == 1
    braced = SpringSystem(square.nodes, np.vstack([square.springs, [[0, 2]]]), 1.0)
    assert stability(braced, fixed).stable


def test_symmetry_check() -> None:
    assert is_symmetric(chain([1.0, 5.0, 2.0]).stiffness_matrix)
    assert not is_symmetric(np.array([[1.0, 2.0], [0.0, 1.0]]))


def test_rank_of_plain_matrices() -> None:
    assert rank(np.diag([1.0, 2.0, 0.0])) == 2
    assert rank(chain(1.0, n_springs=5).stiffness_matrix) == 5


def test_large_free_chain_counts_its_zero_mode() -> None:
    # Big enough to take the sparse (ARPACK) path without any patching.
    system = chain(1.0, n_springs=1500)
    report = stability(system)
    assert report.zero_modes == 1
    assert report.rank == system.n_dofs - 1
    held = stability(system, fixed_dofs(system, [0]))
    assert held.stable
    assert np.isclose(held.smallest_eigenvalue, fixed_free_chain_eigenvalues(1500, 1.0)[0])
