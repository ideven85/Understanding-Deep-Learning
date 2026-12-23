import numpy as np
from typing import List, Tuple


def k_fold_cross_validation(
    n_samples: int, k: int = 5, shuffle: bool = True
) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.

    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)

    Returns:
        List of (train_indices, test_indices) tuples
    """
    # Your code here
    samples = np.arange(n_samples)

    if shuffle:
        np.random.shuffle(samples)

    print(samples)
    # if n_samples % k != 0:
    #
    #
    # else:

    train_indices = []
    
    for i in range(n_samples):
        train_indices.append(samples[i:]



    return [],[]




def main():
    print(k_fold_cross_validation(n_samples=10, k=5, shuffle=False))

if __name__ == '__main__':
    main()