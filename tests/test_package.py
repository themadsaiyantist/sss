"""Smoke test: the package and the core libraries import."""

import numpy as np
import scipy

import sss


def test_package_imports() -> None:
    assert sss.__version__ == "0.1.0"


def test_core_libraries_work() -> None:
    k = np.array([[2.0, -1.0], [-1.0, 2.0]])
    assert np.allclose(np.linalg.eigvalsh(k), [1.0, 3.0])
    assert scipy.__version__
