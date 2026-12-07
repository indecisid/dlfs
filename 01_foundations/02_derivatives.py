from collections.abc import Callable

import numpy as np
from numpy import ndarray


def relu(a: ndarray) -> ndarray:
    return np.clip(a, 0, None)


def deriv(
    func: Callable[[ndarray], ndarray], a: ndarray, delta: float = 0.001
) -> ndarray:
    """
    Finds derivate of a function at each value in a given ndarray
    """
    return (func(a + delta) - func(a - delta)) / (2 * delta)


a = np.array([[1, 2, 3, 4, 5], [-10, 0, -8, -7, -6]])
print("given array:\n", a)
print("\nderivative of x^2 at a:\n", deriv(np.square, a))
print("\nderivative of relu at a:\n", deriv(relu, a))
