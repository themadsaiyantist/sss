"""A spring system: nodes in space joined by linear springs.

Explained in `exp/06-spring-systems.md`.
"""

from dataclasses import dataclass
from functools import cached_property

import numpy as np
import scipy.sparse as sp
from numpy.typing import ArrayLike, NDArray

from sss.core.assembly import assemble_stiffness, spring_geometry

AXIS_NAMES = "xyz"


@dataclass(frozen=True, eq=False)
class SpringSystem:
    """Nodes joined by springs, in 1, 2 or 3 dimensions.

    Degree of freedom (DOF) numbering: node `i`, axis `a` has DOF `i * dim + a`.

    Attributes:
        nodes: node positions, shape (n_nodes, dim). A 1D list is read as a 1D system.
        springs: node index pairs (i, j), shape (n_springs, 2).
        stiffness: spring constants k > 0, shape (n_springs,). A single number is
            used for every spring.
    """

    nodes: NDArray[np.float64]
    springs: NDArray[np.intp]
    stiffness: NDArray[np.float64]

    def __post_init__(self) -> None:
        nodes = np.array(self.nodes, dtype=np.float64)
        if nodes.ndim == 1:
            nodes = nodes[:, np.newaxis]
        springs = np.array(self.springs, dtype=np.intp).reshape(-1, 2)
        stiffness = np.broadcast_to(
            np.asarray(self.stiffness, dtype=np.float64), (len(springs),)
        ).copy()

        if nodes.ndim != 2 or nodes.shape[1] not in (1, 2, 3):
            raise ValueError(f"nodes must have shape (n_nodes, 1 | 2 | 3), got {nodes.shape}")
        if springs.size and (springs.min() < 0 or springs.max() >= len(nodes)):
            raise ValueError("a spring points to a node that does not exist")
        if np.any(springs[:, 0] == springs[:, 1]):
            raise ValueError("a spring cannot join a node to itself")
        if np.any(stiffness <= 0.0):
            raise ValueError("every spring stiffness must be positive")

        for name, value in (("nodes", nodes), ("springs", springs), ("stiffness", stiffness)):
            value.flags.writeable = False
            object.__setattr__(self, name, value)

    @property
    def n_nodes(self) -> int:
        return self.nodes.shape[0]

    @property
    def dim(self) -> int:
        return self.nodes.shape[1]

    @property
    def n_dofs(self) -> int:
        return self.n_nodes * self.dim

    @property
    def n_springs(self) -> int:
        return self.springs.shape[0]

    @cached_property
    def _geometry(self) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        return spring_geometry(self.nodes, self.springs)

    @property
    def directions(self) -> NDArray[np.float64]:
        """Unit vector of every spring, from its first node to its second."""
        return self._geometry[0]

    @property
    def lengths(self) -> NDArray[np.float64]:
        """Rest length of every spring."""
        return self._geometry[1]

    @cached_property
    def stiffness_matrix(self) -> sp.csr_array:
        """The global stiffness matrix K, sparse, shape (n_dofs, n_dofs)."""
        return assemble_stiffness(self.n_dofs, self.springs, self.stiffness, self.directions)

    def dof(self, node: int, axis: int | str = 0) -> int:
        """DOF index of one node along one axis (0, 1, 2 or "x", "y", "z")."""
        a = AXIS_NAMES.index(axis) if isinstance(axis, str) else axis
        if not 0 <= a < self.dim:
            raise ValueError(f"axis {axis!r} does not exist in {self.dim}D")
        return node * self.dim + a

    def as_dof_vector(self, values: ArrayLike) -> NDArray[np.float64]:
        """Flatten per node values (n_nodes, dim) into one DOF vector (n_dofs,)."""
        vector = np.asarray(values, dtype=np.float64).reshape(-1)
        if vector.size != self.n_dofs:
            raise ValueError(f"expected {self.n_dofs} values, got {vector.size}")
        return vector

    def elongations(self, displacements: ArrayLike) -> NDArray[np.float64]:
        """How much each spring gets longer (+) or shorter (-), for small displacements.

        This is the change of length along the spring: e . (u_j - u_i).
        """
        u = self.as_dof_vector(displacements).reshape(self.n_nodes, self.dim)
        relative = u[self.springs[:, 1]] - u[self.springs[:, 0]]
        return np.einsum("sd,sd->s", self.directions, relative)

    def spring_forces(self, displacements: ArrayLike) -> NDArray[np.float64]:
        """Tension (+) or compression (-) in every spring: k * elongation."""
        return self.stiffness * self.elongations(displacements)
