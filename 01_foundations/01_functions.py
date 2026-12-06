import numpy as np
from numpy import ndarray

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("a + b = ", a + b)


# type checked functions
def square(x: ndarray) -> ndarray:
    """
    Square each element of a n-dimensional array
    """
    return np.power(x, 2)


def relu(x: ndarray) -> ndarray:
    """
    rectified linear unit
    """
    return np.maximum(x, 0)


test_array = np.array([-5, 5, 50])
print("relufied = ", relu(test_array))
