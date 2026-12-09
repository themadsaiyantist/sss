"""Numeric settings shared by the whole core.

Every tolerance and size limit lives here, so there is one place to tune them.
The math behind each value is explained in `exp/`.
"""

DENSE_MAX_DOFS = 500
"""Up to this many free DOFs, dense LAPACK routines are used. Above it, sparse ones.

Dense routines have less overhead on small matrices. Sparse routines win on big ones
because they skip the zeros, and a spring system's matrix is almost all zeros.
"""

SPARSE_SOLVER = "auto"
"""Which sparse factorization to use above `DENSE_MAX_DOFS`.

- "auto" → CHOLMOD when it is installed, SuperLU otherwise
- "cholmod" → SuiteSparse sparse Cholesky, the fastest (needs scikit-sparse)
- "superlu" → SciPy's sparse LU in symmetric mode, always available
"""

PIVOT_TOL = 1e-10
"""A factorization pivot below `PIVOT_TOL * largest pivot` counts as zero.

A zero pivot means the matrix is singular, so the system can move without
stretching any spring (it is unstable).
"""

ZERO_EIGEN_TOL = 1e-9
"""An eigenvalue below `ZERO_EIGEN_TOL * largest diagonal entry` counts as zero."""

SYMMETRY_TOL = 1e-12
"""A matrix is symmetric when `max |K - K^T| <= SYMMETRY_TOL * max |K|`."""
