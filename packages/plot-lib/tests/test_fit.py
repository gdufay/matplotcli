import numpy as np
import pytest

from plot_lib.fit import fit_linear, fit_quadratic


@pytest.fixture
def x():
    return np.array([1, 2, 3])


def test_fit_linear(x: np.ndarray):
    assert (fit_linear(x, 1, 0) == np.array([1, 2, 3])).all()
    assert (fit_linear(x, 2, 0) == np.array([2, 4, 6])).all()
    assert (fit_linear(x, 2, 2) == np.array([4, 6, 8])).all()


def test_fit_quadratic(x: np.ndarray):
    assert (fit_quadratic(x, 2, 0, 0) == np.array([2, 8, 18])).all()
    assert (fit_quadratic(x, 2, -1, 0) == np.array([1, 6, 15])).all()
    assert (fit_quadratic(x, 2, 1, 3) == np.array([6, 13, 24])).all()
