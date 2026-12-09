"""Elastic energy stored in a deformed spring system.

Explained in `exp/12-energy.md`.
"""

import numpy as np
import scipy.sparse as sp
from numpy.typing import ArrayLike, NDArray

from sss.core.system import SpringSystem


def elastic_energy(stiffness_matrix: sp.sparray | NDArray[np.float64], u: ArrayLike) -> float:
    """Total stored energy with the quadratic form E = 1/2 u^T K u."""
    vector = np.asarray(u, dtype=np.float64).reshape(-1)
    return 0.5 * float(vector @ (stiffness_matrix @ vector))


def spring_energies(system: SpringSystem, displacements: ArrayLike) -> NDArray[np.float64]:
    """Energy stored in each spring: 1/2 k (elongation)^2. They add up to the total."""
    return 0.5 * system.stiffness * system.elongations(displacements) ** 2
