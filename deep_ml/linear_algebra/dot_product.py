import numpy as np


def matrix_dot_vector(a: list[list[int | float]], b: list[int | float]) -> list[int | float]:
    # Return a list where each element is the dot product of a row of 'a' with 'b'.
    # If the number of columns in 'a' does not match the length of 'b', return -1.
    if len(a[0]) != len(b):
        return [-1]
    else:
        out = [0 for _ in range(len(a))]
        # print(out)
        for i in range(len(a)):
            for j in range(len(a[0])):
                out[i] += a[i][j] * b[j]
            # print(out)
        # print(f"{out=}")
        # return np.dot(a,b)
        return out


a = [[1, 2], [2, 4], [3, 4]]
b = [1, 2]

print(matrix_dot_vector(a, b))
# print(np.dot(a,b))
