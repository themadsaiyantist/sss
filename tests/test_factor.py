"""Factorization backends: choice, shifted factors, quiet failure."""

import numpy as np
import pytest
import scipy.sparse as sp
from conftest import BACKENDS, use_backend

from sss import UnstableSystemError, chain, factorize_spd, fixed_dofs, sparse_backend
from sss.core import factor, settings


def test_auto_prefers_cholmod_when_installed() -> None:
    expected = "cholmod" if factor.cholmod is not None else "superlu"
    assert sparse_backend() == expected


def test_unknown_backend_is_rejected(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(settings, "SPARSE_SOLVER", "magic")
    with pytest.raises(ValueError, match="unknown sparse solver"):
        sparse_backend()


def test_shifted_factor_solves_the_shifted_matrix(path: str) -> None:
    # The free chain is singular, but adding 0.5 on the diagonal makes it positive definite.
    k = chain([1.0, 2.0, 3.0]).stiffness_matrix
    rhs = np.array([1.0, -2.0, 0.5, 3.0])
    x = factorize_spd(k, shift=0.5)(rhs)
    assert np.allclose((k + 0.5 * sp.eye_array(4)) @ x, rhs)


def test_singular_matrix_is_refused(path: str) -> None:
    with pytest.raises(UnstableSystemError):
        factorize_spd(chain([1.0, 2.0, 3.0]).stiffness_matrix)


def test_indefinite_matrix_is_refused(path: str) -> None:
    with pytest.raises(UnstableSystemError):
        factorize_spd(sp.csr_array(np.array([[1.0, 2.0], [2.0, 1.0]])))


def test_failure_prints_nothing(capfd: pytest.CaptureFixture[str], monkeypatch) -> None:
    for name in BACKENDS:
        with monkeypatch.context() as patch:
            use_backend(name, patch)
            with pytest.raises(UnstableSystemError):
                factorize_spd(chain([1.0, 2.0]).stiffness_matrix)
    captured = capfd.readouterr()
    assert captured.err == ""
    assert captured.out == ""


def test_one_factor_many_right_hand_sides(path: str) -> None:
    system = chain([1.0, 2.0, 4.0])
    free = np.flatnonzero(~fixed_dofs(system, [0]))
    solve = factorize_spd(system.stiffness_matrix[free][:, free])
    for load in (1.0, 2.0, -3.0):
        assert np.allclose(
            solve(np.array([0.0, 0.0, load])), load * np.cumsum(1 / np.array([1, 2, 4]))
        )
