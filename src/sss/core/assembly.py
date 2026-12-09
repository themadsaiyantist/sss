"""Build the stiffness matrix K of a spring system, fully vectorized.

Explained in `exp/07-stiffness-matrix.md`.
"""

import numpy as np
import scipy.sparse as sp
from numpy.typing import NDArray


def spring_geometry(
    nodes: NDArray[np.float64], springs: NDArray[np.intp]
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Return the unit direction and the rest length of every spring.

    Args:
        nodes: node positions, shape (n_nodes, dim).
        springs: node index pairs (i, j), shape (n_springs, 2).

    Returns:
        directions: unit vectors from node i to node j, shape (n_springs, dim).
        lengths: rest lengths, shape (n_springs,).
    """
    delta = nodes[springs[:, 1]] - nodes[springs[:, 0]]
    lengths = np.linalg.norm(delta, axis=1)
    if np.any(lengths <= 0.0):
        bad = np.flatnonzero(lengths <= 0.0)
        raise ValueError(f"springs {bad.tolist()} have zero length (both ends at the same spot)")
    return delta / lengths[:, np.newaxis], lengths


def assemble_stiffness(
    n_dofs: int,
    springs: NDArray[np.intp],
    stiffness: NDArray[np.float64],
    directions: NDArray[np.float64],
) -> sp.csr_array:
    """Assemble the global stiffness matrix K in sparse CSR format.

    Each spring s between nodes i and j, with stiffness k and unit direction e,
    adds the block B = k * e e^T at (i, i) and (j, j), and -B at (i, j) and (j, i).
    All springs are handled at once with array operations, no Python loop.

    Args:
        n_dofs: total degrees of freedom, n_nodes * dim.
        springs: node index pairs, shape (n_springs, 2).
        stiffness: spring constants, shape (n_springs,).
        directions: unit vectors from `spring_geometry`, shape (n_springs, dim).

    Returns:
        K as a `scipy.sparse.csr_array`, shape (n_dofs, n_dofs).
    """
    n_springs, dim = directions.shape
    block = stiffness[:, None, None] * directions[:, :, None] * directions[:, None, :]

    axes = np.arange(dim)
    dof_i = springs[:, 0, None] * dim + axes
    dof_j = springs[:, 1, None] * dim + axes

    # The four blocks of every spring: (i, i), (j, j), (i, j), (j, i).
    row_dofs = np.stack([dof_i, dof_j, dof_i, dof_j])
    col_dofs = np.stack([dof_i, dof_j, dof_j, dof_i])
    shape = (4, n_springs, dim, dim)
    rows = np.broadcast_to(row_dofs[..., :, None], shape).ravel()
    cols = np.broadcast_to(col_dofs[..., None, :], shape).ravel()
    values = np.stack([block, block, -block, -block]).ravel()

    # Converting COO to CSR adds up entries that land on the same spot.
    matrix = sp.coo_array((values, (rows, cols)), shape=(n_dofs, n_dofs)).tocsr()
    matrix.eliminate_zeros()
    return matrix
