import numpy as np

import math


def softmax(scores: list[float]) -> list[float]:
    # Your code here
    flag = False
    for x in scores:
        if x > 709:
            flag = True
    if flag:
        maximum = max(scores)
        count = 0
        for z in scores:
            if z == maximum:
                count += 1
        out = []
        for z in scores:
            if z < maximum:
                out.append(0)
            else:
                out.append(1 / count)
        return out

    return list([(float(x)) for x in np.exp(scores) / np.sum(np.exp(scores))])


def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here

    last = np.log(np.sum(np.exp(scores)))

    return np.array([z - last for z in scores])


A = np.array([-1, 1, 100, 5, -1])
Z = np.array([1, 2, 3])

print(log_softmax(Z))
