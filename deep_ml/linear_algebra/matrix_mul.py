import numpy as np


def matrixmul(a: list[list[int | float]], b: list[list[int | float]]) -> list[list[int | float]]:

    if len(a[0]) != len(b):
        return -1

    out = [[0 for _ in range(len(a))] for _ in range(len(b[0]))]
    i = 0
    for row in a:
        for col in b[i]:
            pass
        print(out)
    return out
    # print(out)
    # for row1,row2 in zip(a,b):
    #     pass
    #
    # print(out)
    # out = -1
    # try:
    #     out=np.matmul(a,b).tolist()
    #     return out
    # except Exception as e:
    #     return out


A = [[1, 2], [2, 4]]
B = [[2, 1], [3, 4]]
print(B[0])


print(matrixmul(A, B))
# print(matrixmul(A,B))
