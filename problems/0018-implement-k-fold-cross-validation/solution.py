import numpy as np
from typing import List, Tuple

def k_fold_cross_validation(n_samples: int, k: int = 5, shuffle: bool = True) -> List[Tuple[List[int], List[int]]]:
    """
    Generate train/test index splits for k-fold cross-validation.
    
    Args:
        n_samples: Total number of samples in the dataset
        k: Number of folds (default 5)
        shuffle: Whether to shuffle indices before splitting (default True)
    
    Returns:
        List of (train_indices, test_indices) tuples
    """
    test_indices = []
    train_indices = []
    rem = n_samples % k
    start = 0
    if shuffle == False:
        arr = list(range(n_samples))
        sz = n_samples // k 

        for i in range(k):
                fold_size = sz + (1 if i < rem else 0)

                end = start + fold_size

                test = arr[start:end]
                train = arr[:start] + arr[end:]

                test_indices.append(test)
                train_indices.append(train)

                start = end

           
    if shuffle == True:
       arr = list(range(n_samples))
       np.random.shuffle(arr)
       sz = n_samples // k 
       for i in range(k):
                fold_size = sz + (1 if i == 0 else 0) if i < rem else sz

                end = start + fold_size

                test = arr[start:end]
                train = arr[:start] + arr[end:]

                test_indices.append(test)
                train_indices.append(train)

                start = end
    
    return list(zip(train_indices, test_indices))
    # Your code here
    pass