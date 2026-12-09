"""sss: stability of spring systems, explained with linear algebra."""

from sss.core import (
    Modes,
    SpringSystem,
    StabilityReport,
    StaticSolution,
    UnstableSystemError,
    elastic_energy,
    factorize_spd,
    fixed_dofs,
    free_dofs,
    is_symmetric,
    modes,
    rank,
    reduced_stiffness,
    solve_spd,
    solve_static,
    sparse_backend,
    spring_energies,
    stability,
)
from sss.models import chain

__version__ = "0.1.0"

__all__ = [
    "Modes",
    "SpringSystem",
    "StabilityReport",
    "StaticSolution",
    "UnstableSystemError",
    "chain",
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
