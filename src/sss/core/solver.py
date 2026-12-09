"""Static equilibrium: solve K u = f on the free DOFs.

Explained in `exp/10-solving.md`.
"""

from dataclasses import dataclass

import numpy as np
import scipy.sparse as sp
from numpy.typing import ArrayLike, NDArray

from sss.core.energy import elastic_energy
from sss.core.factor import UnstableSystemError, factorize_spd
from sss.core.supports import free_dofs, reduced_stiffness
from sss.core.system import SpringSystem

__all__ = ["StaticSolution", "UnstableSystemError", "solve_spd", "solve_static"]


@dataclass(frozen=True)
class StaticSolution:
    """Result of a static solve.

    Attributes:
        displacements: how far each node moves, shape (n_nodes, dim).
        reactions: forces the supports push back with, shape (n_nodes, dim).
            Zero at free DOFs.
        energy: total stored elastic energy, 1/2 u^T K u.
    """

    displacements: NDArray[np.float64]
    reactions: NDArray[np.float64]
    energy: float


def solve_static(
    system: SpringSystem,
    forces: ArrayLike,
    fixed: ArrayLike | None = None,
) -> StaticSolution:
    """Find the displacements u that balance the forces f: K u = f.

    Args:
        system: the spring system.
        forces: force on every node, shape (n_nodes, dim) or (n_dofs,).
        fixed: boolean mask of fixed DOFs, from `fixed_dofs`. None fixes nothing.

    Returns:
        The displacements, the support reactions and the stored energy.

    Raises:
        UnstableSystemError: the supports do not stop every free motion.
    """
    f = system.as_dof_vector(forces)
    free = free_dofs(system, fixed)
    u = np.zeros(system.n_dofs)
    if free.size:
        u[free] = solve_spd(reduced_stiffness(system, free), f[free])

    k_u = system.stiffness_matrix @ u
    reactions = k_u - f
    reactions[free] = 0.0
    shape = (system.n_nodes, system.dim)
    return StaticSolution(
        displacements=u.reshape(shape),
        reactions=reactions.reshape(shape),
        energy=elastic_energy(system.stiffness_matrix, u),
    )


def solve_spd(matrix: sp.sparray, rhs: NDArray[np.float64]) -> NDArray[np.float64]:
    """Solve A x = b for a symmetric A, and refuse if A is not positive definite.

    The backend (dense Cholesky, CHOLMOD or SuperLU) is chosen in `factor.py`.

    Raises:
        UnstableSystemError: A is singular or not positive definite.
    """
    return factorize_spd(matrix)(rhs)
