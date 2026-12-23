import numpy as np


def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    maximum = np.max(data)
    minimum = np.min(data)

    mean = np.mean(data)
    sigma = np.std(data)
    standardised, normalized = [], []
    for col in data:
        standardised.append((col - np.mean(col) / np.std(col)))
        normalized.append(col - np.max(col) / (np.max(col) - np.min(col)))

    return np.array(standardised), np.array(normalized)


data = np.array([[1, 2], [3, 4], [5, 6]])
# print(np.max(data,axis=-1),np.mean(data,axis=-1),np.min(data))
mean = np.mean(data)
sigma = np.std(data)
# print(data-mean/sigma)
print(feature_scaling(data))
