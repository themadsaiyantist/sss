"""Shared test systems and a switch that forces each solver backend."""

import numpy as np
import pytest

from sss import SpringSystem
from sss.core import factor, settings

BACKENDS = ["dense", "superlu", "cholmod"]


def use_backend(name: str, monkeypatch: pytest.MonkeyPatch) -> None:
    """Force one backend: dense LAPACK, or a sparse one even for tiny matrices."""
    if name == "dense":
        return
    if name == "cholmod" and factor.cholmod is None:
        pytest.skip("CHOLMOD is not installed")
    monkeypatch.setattr(settings, "DENSE_MAX_DOFS", 0)
    monkeypatch.setattr(settings, "SPARSE_SOLVER", name)


@pytest.fixture(params=BACKENDS)
def path(request: pytest.FixtureRequest, monkeypatch: pytest.MonkeyPatch) -> str:
    """Run a test once per backend: dense LAPACK, SuperLU and CHOLMOD."""
    use_backend(request.param, monkeypatch)
    return request.param


@pytest.fixture
def triangle() -> SpringSystem:
    """Three nodes, three springs: the smallest rigid shape in 2D."""
    return SpringSystem(
        nodes=[[0.0, 0.0], [2.0, 0.0], [1.0, 1.5]],
        springs=[[0, 1], [1, 2], [2, 0]],
        stiffness=[3.0, 1.0, 2.0],
    )


@pytest.fixture
def square() -> SpringSystem:
    """Four nodes in a square, four sides, no diagonal: it can sway sideways."""
    return SpringSystem(
        nodes=[[0.0, 0.0], [1.0, 0.0], [1.0, 1.0], [0.0, 1.0]],
        springs=[[0, 1], [1, 2], [2, 3], [3, 0]],
        stiffness=1.0,
    )


@pytest.fixture
def tetrahedron() -> SpringSystem:
    """Four nodes, six springs: the smallest rigid shape in 3D."""
    nodes = np.array([[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    springs = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]
    return SpringSystem(nodes=nodes, springs=springs, stiffness=[1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
