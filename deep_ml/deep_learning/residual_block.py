import numpy as np


# Revise Daily
def relu(x: np.ndarray):

    return np.array([max(0, k) for k in x])


def residual_block(x: np.ndarray, w1: np.ndarray, w2: np.ndarray) -> np.ndarray:
    # Your code here
    z = x @ w1.T
    # print(z)
    z = relu(z)
    # print(z)
    z = z @ w2.T
    # print(z)
    z = relu(z)
    # print(z)
    z = z + x

    return relu(z)


#
x = np.array([1.0, 2.0])
w1 = np.array([[1.0, 0.0], [0.0, 1.0]])
w2 = np.array([[0.5, 0.0], [0.0, 0.5]])
print(residual_block(x, w1, w2))
x = np.array([-1.0, 2.0])
w1 = np.array([[1.0, 0.0], [0.0, 1.0]])
w2 = np.array([[0.5, 0.0], [0.0, 0.5]])
print(residual_block(x, w1, w2))
x = np.array([0.0, 0.0])
w1 = np.array([[1.0, 0.0], [0.0, 1.0]])
w2 = np.array([[0.5, 0.0], [0.0, 0.5]])
print(residual_block(x, w1, w2))
x = np.array([1.0, 2.0])
w1 = np.array([[1.0, -1.0], [0.5, 0.5]])
w2 = np.array([[1.0, 2.0], [-1.0, 1.0]])
print(np.round(residual_block(x, w1, w2), 4).tolist())
