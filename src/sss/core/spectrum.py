"""Eigenvalues, modes, symmetry, rank and stability of K.

Explained in `exp/08-properties-of-k.md`, `exp/09-supports-and-rank.md` and
`exp/11-modes-and-stability.md`.
"""

from dataclasses import dataclass

import numpy as np
import scipy.linalg as la
import scipy.sparse as sp
import scipy.sparse.linalg as spla
from numpy.typing import ArrayLike, NDArray

from sss.core import settings
from sss.core.factor import factorize_spd
from sss.core.supports import free_dofs, reduced_stiffness
from sss.core.system import SpringSystem


@dataclass(frozen=True)
class Modes:
    """Eigenvalues of K, smallest first, with their mode shapes.

    Attributes:
        values: eigenvalues, ascending, shape (count,).
        shapes: one mode shape per eigenvalue, shape (count, n_nodes, dim).
            Fixed DOFs are zero. Each shape has length 1 and its largest entry positive.
    """

    values: NDArray[np.float64]
    shapes: NDArray[np.float64]


@dataclass(frozen=True)
class StabilityReport:
    """What K says about the stability of a supported system.

    Attributes:
        n_free_dofs: how many DOFs can move.
        rank: rank of K on the free DOFs.
        zero_modes: free motions that stretch no spring (n_free_dofs - rank).
        smallest_eigenvalue: the softest stiffness of the system.
        symmetric: whether K equals its transpose.
    """

    n_free_dofs: int
    rank: int
    zero_modes: int
    smallest_eigenvalue: float
    symmetric: bool

    @property
    def stable(self) -> bool:
        """Stable means no zero modes, so K on the free DOFs is positive definite."""
        return self.zero_modes == 0


def modes(system: SpringSystem, fixed: ArrayLike | None = None, count: int | None = None) -> Modes:
    """The `count` smallest eigenvalues of K on the free DOFs, with mode shapes.

    Args:
        system: the spring system.
        fixed: boolean mask of fixed DOFs. None fixes nothing.
        count: how many modes to return. None returns all of them.
    """
    free = free_dofs(system, fixed)
    values, vectors = smallest_eigenpairs(reduced_stiffness(system, free), count)

    full = np.zeros((system.n_dofs, values.size))
    full[free] = vectors
    biggest = np.argmax(np.abs(full), axis=0)
    full *= np.sign(full[biggest, np.arange(values.size)])
    return Modes(values=values, shapes=full.T.reshape(values.size, system.n_nodes, system.dim))


def stability(system: SpringSystem, fixed: ArrayLike | None = None) -> StabilityReport:
    """Check symmetry, rank and zero modes of K on the free DOFs."""
    free = free_dofs(system, fixed)
    matrix = reduced_stiffness(system, free)
    if free.size == 0:
        return StabilityReport(0, 0, 0, float("inf"), symmetric=True)
    values = smallest_eigenvalues_until_nonzero(matrix)
    zero = int(np.count_nonzero(is_zero_eigenvalue(values, matrix)))
    return StabilityReport(
        n_free_dofs=int(free.size),
        rank=int(free.size) - zero,
        zero_modes=zero,
        smallest_eigenvalue=float(values[0]),
        symmetric=is_symmetric(matrix),
    )


def rank(matrix: sp.sparray | NDArray[np.float64]) -> int:
    """Rank of a symmetric positive semidefinite matrix: size minus zero eigenvalues."""
    csr = sp.csr_array(matrix)
    values = smallest_eigenvalues_until_nonzero(csr)
    return csr.shape[0] - int(np.count_nonzero(is_zero_eigenvalue(values, csr)))


def is_symmetric(matrix: sp.sparray | NDArray[np.float64]) -> bool:
    """True when K equals its transpose, up to rounding."""
    csr = sp.csr_array(matrix)
    difference = csr - csr.T
    if difference.nnz == 0:
        return True
    return bool(abs(difference).max() <= settings.SYMMETRY_TOL * abs(csr).max())


def is_zero_eigenvalue(values: NDArray[np.float64], matrix: sp.csr_array) -> NDArray[np.bool_]:
    """Which eigenvalues count as zero, relative to the size of the matrix entries."""
    scale = float(np.abs(matrix.diagonal()).max()) if matrix.shape[0] else 1.0
    return values <= settings.ZERO_EIGEN_TOL * scale


def smallest_eigenpairs(
    matrix: sp.csr_array, count: int | None
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Smallest eigenvalues and eigenvectors of a symmetric matrix, ascending.

    Small matrix or all eigenpairs: dense LAPACK `eigh`.
    Large matrix and a few eigenpairs: ARPACK `eigsh` in shift invert mode, with the
    shift a little below zero, so it works even when the matrix is singular. The
    shifted matrix is factored once by `factorize_spd` (CHOLMOD when installed), and
    ARPACK reuses that factor at every step.
    """
    n = matrix.shape[0]
    if n == 0:
        return np.zeros(0), np.zeros((0, 0))
    count = n if count is None else min(count, n)
    if n <= settings.DENSE_MAX_DOFS or count >= n - 1:
        return la.eigh(matrix.toarray(), subset_by_index=[0, count - 1], check_finite=False)

    shift = -1e-6 * float(np.abs(matrix.diagonal()).max())
    solve = factorize_spd(matrix, shift=-shift)
    inverse = spla.LinearOperator(matrix.shape, matvec=solve, dtype=np.float64)
    values, vectors = spla.eigsh(matrix, k=count, sigma=shift, which="LM", OPinv=inverse)
    order = np.argsort(values)
    return values[order], vectors[:, order]


def smallest_eigenvalues_until_nonzero(matrix: sp.csr_array) -> NDArray[np.float64]:
    """Smallest eigenvalues, enough of them to include at least one nonzero one.

    Dense when small. When large, asks ARPACK for a few and doubles the count until a
    nonzero eigenvalue shows up, so every zero eigenvalue is counted.
    """
    n = matrix.shape[0]
    if n <= settings.DENSE_MAX_DOFS:
        return la.eigvalsh(matrix.toarray(), check_finite=False)
    count = min(12, n)
    while True:
        values, _ = smallest_eigenpairs(matrix, count)
        if not is_zero_eigenvalue(values, matrix).all() or count == n:
            return values
        count = min(2 * count, n)
