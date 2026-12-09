"""Factor a symmetric positive definite matrix once, then solve with it many times.

Explained in `exp/10-solving.md`.

Three backends, picked by size and by `settings.SPARSE_SOLVER`:

- dense LAPACK Cholesky, for small matrices
- CHOLMOD sparse Cholesky (SuiteSparse, through scikit-sparse), the fastest for big ones
- SciPy SuperLU in symmetric mode, the fallback when CHOLMOD is not installed

Every backend refuses a matrix that is not positive definite by raising
`UnstableSystemError`, so solving and the stability test are the same step.
"""

import os
import sys
from collections.abc import Callable, Iterator
from contextlib import contextmanager

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from numpy.typing import NDArray

from sss.core import settings

try:
    from sksparse import cholmod
except ImportError:  # SuiteSparse missing on this machine: SuperLU takes over
    cholmod = None

type Solve = Callable[[NDArray[np.float64]], NDArray[np.float64]]

UNSTABLE_MESSAGE = (
    "the system is unstable: K is singular on the free DOFs, "
    "so some motion stretches no spring (add supports or springs)"
)


class UnstableSystemError(np.linalg.LinAlgError):
    """K is singular on the free DOFs: some motion stretches no spring.

    The system has no single equilibrium, so `K u = f` cannot be solved.
    """


def sparse_backend() -> str:
    """Name of the sparse backend in use: "cholmod" or "superlu"."""
    choice = settings.SPARSE_SOLVER
    if choice == "auto":
        return "cholmod" if cholmod is not None else "superlu"
    if choice == "cholmod" and cholmod is None:
        raise ImportError("CHOLMOD is not installed, see PERM.md and docs/getting-started.md")
    if choice not in ("cholmod", "superlu"):
        raise ValueError(f"unknown sparse solver {choice!r}")
    return choice


def factorize_spd(matrix: sp.sparray, shift: float = 0.0) -> Solve:
    """Factor `A + shift * I` and return a function that solves `(A + shift I) x = b`.

    Raises:
        UnstableSystemError: the matrix is singular or not positive definite.
    """
    n = matrix.shape[0]
    if n <= settings.DENSE_MAX_DOFS:
        return _factor_dense(matrix, shift)
    if sparse_backend() == "cholmod":
        return _factor_cholmod(matrix, shift)
    return _factor_superlu(matrix, shift)


def _factor_dense(matrix: sp.sparray, shift: float) -> Solve:
    dense = matrix.toarray()
    if shift:
        dense[np.diag_indices_from(dense)] += shift
    try:
        factor = la.cho_factor(dense, lower=True, check_finite=False)
    except np.linalg.LinAlgError as error:
        raise UnstableSystemError(UNSTABLE_MESSAGE) from error
    _check_pivots(np.diag(factor[0]) ** 2)
    return lambda rhs: la.cho_solve(factor, rhs, check_finite=False)


def _factor_cholmod(matrix: sp.sparray, shift: float) -> Solve:
    with _quiet_c_stderr():
        try:
            factor = cholmod.cho_factor(sp.csc_array(matrix), beta=shift, lower=True)
        except cholmod.CholmodNotPositiveDefiniteError as error:
            raise UnstableSystemError(UNSTABLE_MESSAGE) from error
    # rcond is (smallest diagonal of L / largest diagonal of L) squared: the pivot ratio.
    if factor.rcond <= settings.PIVOT_TOL:
        raise UnstableSystemError(UNSTABLE_MESSAGE)
    return factor.solve


def _factor_superlu(matrix: sp.sparray, shift: float) -> Solve:
    shifted = sp.csc_array(matrix)
    if shift:
        shifted = sp.csc_array(shifted + shift * sp.eye_array(matrix.shape[0], format="csc"))
    try:
        lu = spla.splu(
            shifted,
            permc_spec="MMD_AT_PLUS_A",
            diag_pivot_thresh=0.0,
            options={"SymmetricMode": True},
        )
    except RuntimeError as error:
        raise UnstableSystemError(UNSTABLE_MESSAGE) from error
    _check_pivots(lu.U.diagonal())
    return lu.solve


def _check_pivots(pivots: NDArray[np.float64]) -> None:
    if pivots.min() <= settings.PIVOT_TOL * np.abs(pivots).max():
        raise UnstableSystemError(UNSTABLE_MESSAGE)


@contextmanager
def _quiet_c_stderr() -> Iterator[None]:
    """Hide what C code prints to stderr (CHOLMOD prints a warning on failure).

    The failure itself is not hidden: it still raises `UnstableSystemError`.
    """
    sys.stderr.flush()
    saved = os.dup(2)
    try:
        with open(os.devnull, "w") as devnull:
            os.dup2(devnull.fileno(), 2)
        yield
    finally:
        os.dup2(saved, 2)
        os.close(saved)
