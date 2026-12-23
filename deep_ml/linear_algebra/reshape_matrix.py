import numpy as np


def reshape_matrix(
    a: list[list[int | float]], new_shape: tuple[int, int]
) -> list[list[int | float]]:
    # Write your code here and return a python list after reshaping by using numpy's tolist() method

    matrix = np.array(a)
    reshaped_matrix = []
    try:
        reshaped_matrix = matrix.reshape(new_shape).tolist()
        return reshaped_matrix
    except Exception as e:
        return reshaped_matrix


print(reshape_matrix([[1, 2, 3, 4], [5, 6, 7, 8]], (5, 2)))
