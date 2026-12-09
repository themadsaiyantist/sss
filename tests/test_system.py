"""SpringSystem: input checks, DOF numbering, geometry, elongations."""

import numpy as np
import pytest

from sss import SpringSystem, chain


def test_shapes_and_counts() -> None:
    system = chain([1.0, 2.0, 3.0])
    assert (system.n_nodes, system.dim, system.n_dofs, system.n_springs) == (4, 1, 4, 3)


def test_dof_numbering() -> None:
    system = SpringSystem(nodes=[[0, 0], [1, 0]], springs=[[0, 1]], stiffness=1.0)
    assert system.dof(1, "y") == 3
    assert system.dof(1, 0) == 2
    with pytest.raises(ValueError, match="does not exist"):
        system.dof(0, "z")


def test_arrays_are_read_only() -> None:
    system = chain(1.0, n_springs=2)
    with pytest.raises(ValueError, match="read-only"):
        system.nodes[0, 0] = 5.0


@pytest.mark.parametrize(
    ("nodes", "springs", "stiffness", "message"),
    [
        ([[0, 0], [1, 0]], [[0, 2]], 1.0, "does not exist"),
        ([[0, 0], [1, 0]], [[1, 1]], 1.0, "itself"),
        ([[0, 0], [1, 0]], [[0, 1]], 0.0, "positive"),
        ([[0, 0], [0, 0]], [[0, 1]], 1.0, "zero length"),
        (np.zeros((2, 4)), [[0, 1]], 1.0, "shape"),
    ],
)
def test_bad_input_is_rejected(nodes, springs, stiffness, message) -> None:
    with pytest.raises(ValueError, match=message):
        SpringSystem(nodes=nodes, springs=springs, stiffness=stiffness).stiffness_matrix  # noqa: B018


def test_directions_and_lengths() -> None:
    system = SpringSystem(nodes=[[0, 0], [3, 4]], springs=[[0, 1]], stiffness=1.0)
    assert np.allclose(system.lengths, [5.0])
    assert np.allclose(system.directions, [[0.6, 0.8]])


def test_elongation_only_counts_motion_along_the_spring() -> None:
    system = SpringSystem(nodes=[[0, 0], [1, 0]], springs=[[0, 1]], stiffness=2.0)
    along = [[0, 0], [0.1, 0]]
    across = [[0, 0], [0, 0.1]]
    assert np.allclose(system.elongations(along), [0.1])
    assert np.allclose(system.elongations(across), [0.0])
    assert np.allclose(system.spring_forces(along), [0.2])


def test_chain_builder() -> None:
    system = chain(2.0, n_springs=3, spacing=0.5)
    assert np.allclose(system.nodes[:, 0], [0.0, 0.5, 1.0, 1.5])
    assert np.allclose(system.stiffness, 2.0)
    with pytest.raises(ValueError, match="stiffness values"):
        chain([1.0, 2.0], n_springs=3)
