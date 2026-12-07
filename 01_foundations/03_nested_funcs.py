from collections.abc import Callable

import numpy as np
from numpy import ndarray


def relu(a: ndarray) -> ndarray:
    return np.clip(a, 0, None)


Array_Func = Callable[[ndarray], ndarray]
Chain = list[Array_Func]


def chain_funcs(chain: Chain, a: ndarray) -> ndarray:
    """
    Evaluates output of multiply nested functions
    """
    for func in chain:
        a = func(a)

    return a


chain = [np.square, np.tanh, np.abs]
a = np.array([[1, 2, 3, 4], [-5, 4, -54, -90]])
print("after chaining:\n", chain_funcs(chain, a))
