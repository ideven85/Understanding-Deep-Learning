import numpy as np


def to_categorical(x: np.ndarray, n_col=None):
    # Your code here
    # x-> [1,2,0]
    rows = len(x)
    # print(max(x)+1)
    columns = max(x) + 1 if n_col is None else n_col
    # print(columns)
    # todo
    out = [[0 for _ in range(columns)] for row in range(rows)]
    print(out)
    # out = [[1 if x[col]!=0 else 0 for col in range(columns) ] for row in range(rows)]

    # [0,1,2,1,0]-> first,second,third,second,first
    for i in range(rows):
        index = x[i]
        if index >= columns:
            continue
        out[i][index] = 1

    return np.array(out)


x = np.array([0, 1, 2, 1, 0])
print(to_categorical(x))
print(to_categorical(x, 2))
print(to_categorical(np.array([0, 0, 0])).tolist())
print(to_categorical(np.array([1, 2, 0]), 5).tolist())
