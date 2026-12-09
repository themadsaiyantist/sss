"""Supports: which DOFs are held in place.

Explained in `exp/09-supports-and-rank.md`.
"""

from collections.abc import Iterable

import numpy as np
import scipy.sparse as sp
from numpy.typing import ArrayLike, NDArray

from sss.core.system import AXIS_NAMES, SpringSystem


def fixed_dofs(
    system: SpringSystem,
    nodes: ArrayLike,
    axes: Iterable[int | str] | str | None = None,
) -> NDArray[np.bool_]:
    """Mark DOFs as fixed (held in place).

    Combine several calls with `|`, for example a pin and a roller:
    `fixed_dofs(s, [0]) | fixed_dofs(s, [5], "y")`.

    Args:
        system: the spring system.
        nodes: indices of the nodes to hold.
        axes: which axes to hold, like "xy", [0, 1] or "y". None holds every axis.

    Returns:
        Boolean mask, shape (n_dofs,), True where a DOF is fixed.
    """
    node_ids = np.atleast_1d(np.asarray(nodes, dtype=np.intp))
    if axes is None:
        axis_ids = list(range(system.dim))
    else:
        axis_ids = [AXIS_NAMES.index(a) if isinstance(a, str) else int(a) for a in axes]
    if any(not 0 <= a < system.dim for a in axis_ids):
        raise ValueError(f"axes {axes!r} do not all exist in {system.dim}D")
    if node_ids.size and (node_ids.min() < 0 or node_ids.max() >= system.n_nodes):
        raise ValueError("a fixed node does not exist")

    mask = np.zeros((system.n_nodes, system.dim), dtype=bool)
    mask[np.ix_(node_ids, axis_ids)] = True
    return mask.reshape(-1)


def free_dofs(system: SpringSystem, fixed: ArrayLike | None) -> NDArray[np.intp]:
    """Indices of the DOFs that are free to move."""
    if fixed is None:
        return np.arange(system.n_dofs)
    mask = np.asarray(fixed, dtype=bool)
    if mask.shape != (system.n_dofs,):
        raise ValueError(f"fixed mask must have shape ({system.n_dofs},), got {mask.shape}")
    return np.flatnonzero(~mask)


def reduced_stiffness(system: SpringSystem, free: NDArray[np.intp]) -> sp.csr_array:
    """K restricted to the free DOFs: keep their rows and columns, drop the rest."""
    return system.stiffness_matrix[free][:, free]
