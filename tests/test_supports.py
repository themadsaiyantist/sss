"""Supports: fixed DOF masks and the reduced matrix."""

import numpy as np
import pytest

from sss import SpringSystem, chain, fixed_dofs, free_dofs, reduced_stiffness


def test_fix_whole_node(square: SpringSystem) -> None:
    mask = fixed_dofs(square, [0])
    assert mask.tolist() == [True, True, False, False, False, False, False, False]


def test_pin_and_roller(square: SpringSystem) -> None:
    mask = fixed_dofs(square, [0]) | fixed_dofs(square, [1], "y")
    assert np.flatnonzero(mask).tolist() == [0, 1, 3]
    assert free_dofs(square, mask).tolist() == [2, 4, 5, 6, 7]


def test_bad_supports_are_rejected(square: SpringSystem) -> None:
    with pytest.raises(ValueError, match="do not all exist"):
        fixed_dofs(square, [0], "z")
    with pytest.raises(ValueError, match="does not exist"):
        fixed_dofs(square, [9])
    with pytest.raises(ValueError, match="shape"):
        free_dofs(square, [True, False])


def test_reduced_matrix_drops_rows_and_columns() -> None:
    system = chain([1.0, 2.0, 3.0])
    free = free_dofs(system, fixed_dofs(system, [0]))
    expected = np.array([[3.0, -2.0, 0.0], [-2.0, 5.0, -3.0], [0.0, -3.0, 3.0]])
    assert np.array_equal(reduced_stiffness(system, free).toarray(), expected)
