"""A 1D chain: nodes on a line, each joined to the next by one spring.

Explained in `exp/06-spring-systems.md`.
"""

import numpy as np
from numpy.typing import ArrayLike

from sss.core.system import SpringSystem


def chain(
    stiffness: ArrayLike = 1.0, n_springs: int | None = None, spacing: float = 1.0
) -> SpringSystem:
    """Build a straight chain of springs along the x axis.

    Args:
        stiffness: one k for every spring, or a list with one k per spring.
        n_springs: number of springs. Needed only when `stiffness` is a single number.
        spacing: distance between neighbouring nodes.

    Example:
        `chain([1, 2, 3])` gives 4 nodes and 3 springs with k = 1, 2, 3.
    """
    k = np.atleast_1d(np.asarray(stiffness, dtype=np.float64))
    if n_springs is None:
        n_springs = k.size
    elif k.size not in (1, n_springs):
        raise ValueError(f"got {k.size} stiffness values for {n_springs} springs")
    if n_springs < 1:
        raise ValueError("a chain needs at least one spring")

    nodes = spacing * np.arange(n_springs + 1, dtype=np.float64)
    springs = np.column_stack([np.arange(n_springs), np.arange(1, n_springs + 1)])
    return SpringSystem(nodes=nodes, springs=springs, stiffness=np.broadcast_to(k, (n_springs,)))
