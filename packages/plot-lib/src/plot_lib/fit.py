import numpy as np


def fit_linear(x: np.ndarray, a: float, b: float) -> np.ndarray:
    return a * x + b


def fit_quadratic(x: np.ndarray, a: float, b: float, c: float) -> np.ndarray:
    return a * x**2 + b * x + c


FIT_FUNCTION_MAP = {
    "linear": fit_linear,
    "quadratic": fit_quadratic,
}
