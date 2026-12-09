"""The shared math core: one engine for 1D, 2D and 3D spring systems."""

from sss.core.energy import elastic_energy, spring_energies
from sss.core.factor import factorize_spd, sparse_backend
from sss.core.solver import StaticSolution, UnstableSystemError, solve_spd, solve_static
from sss.core.spectrum import Modes, StabilityReport, is_symmetric, modes, rank, stability
from sss.core.supports import fixed_dofs, free_dofs, reduced_stiffness
from sss.core.system import SpringSystem

__all__ = [
    "Modes",
    "SpringSystem",
    "StabilityReport",
    "StaticSolution",
    "UnstableSystemError",
    "elastic_energy",
    "factorize_spd",
    "fixed_dofs",
    "free_dofs",
    "is_symmetric",
    "modes",
    "rank",
    "reduced_stiffness",
    "solve_spd",
    "solve_static",
    "sparse_backend",
    "spring_energies",
    "stability",
]
