import numpy as np


def make_diagonal(x: np.ndarray):
    # Your code here
    if x is None:
        return None
    n = x.shape[0]
    return np.array([[0 if i != j else x[i] for i in range(n)] for j in range(n)])


print(make_diagonal(np.array([1, 2, 3])))
