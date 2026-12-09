"""Assembly of K: hand checked matrices, structure and invariance."""

import numpy as np

from sss import SpringSystem, chain


def test_chain_matrix_by_hand() -> None:
    k = chain([1.0, 2.0, 3.0]).stiffness_matrix.toarray()
    expected = np.array(
        [
            [1.0, -1.0, 0.0, 0.0],
            [-1.0, 3.0, -2.0, 0.0],
            [0.0, -2.0, 5.0, -3.0],
            [0.0, 0.0, -3.0, 3.0],
        ]
    )
    assert np.array_equal(k, expected)


def test_diagonal_spring_block_by_hand() -> None:
    # A spring at 45 degrees: e = (1, 1) / sqrt(2), so e e^T = [[1, 1], [1, 1]] / 2.
    system = SpringSystem(nodes=[[0, 0], [1, 1]], springs=[[0, 1]], stiffness=4.0)
    b = np.array([[2.0, 2.0], [2.0, 2.0]])
    assert np.allclose(system.stiffness_matrix.toarray(), np.block([[b, -b], [-b, b]]))


def test_rows_sum_to_zero(triangle: SpringSystem, tetrahedron: SpringSystem) -> None:
    # Moving every node by the same amount stretches nothing, so K times a shift is 0.
    for system in (chain([1.0, 2.0]), triangle, tetrahedron):
        k = system.stiffness_matrix
        for axis in range(system.dim):
            shift = np.zeros((system.n_nodes, system.dim))
            shift[:, axis] = 1.0
            assert np.allclose(k @ shift.reshape(-1), 0.0)


def test_horizontal_spring_stores_no_zeros() -> None:
    system = SpringSystem(nodes=[[0, 0], [1, 0]], springs=[[0, 1]], stiffness=1.0)
    assert system.stiffness_matrix.nnz == 4


def test_eigenvalues_do_not_change_when_rotated(triangle: SpringSystem) -> None:
    angle = 0.7
    rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    turned = SpringSystem(
        nodes=triangle.nodes @ rotation.T, springs=triangle.springs, stiffness=triangle.stiffness
    )
    before = np.linalg.eigvalsh(triangle.stiffness_matrix.toarray())
    after = np.linalg.eigvalsh(turned.stiffness_matrix.toarray())
    assert np.allclose(before, after)


def test_vectorized_assembly_matches_a_plain_loop(tetrahedron: SpringSystem) -> None:
    system = tetrahedron
    d = system.dim
    expected = np.zeros((system.n_dofs, system.n_dofs))
    for (i, j), k, e in zip(system.springs, system.stiffness, system.directions, strict=True):
        b = k * np.outer(e, e)
        si, sj = slice(i * d, i * d + d), slice(j * d, j * d + d)
        expected[si, si] += b
        expected[sj, sj] += b
        expected[si, sj] -= b
        expected[sj, si] -= b
    assert np.allclose(system.stiffness_matrix.toarray(), expected)
