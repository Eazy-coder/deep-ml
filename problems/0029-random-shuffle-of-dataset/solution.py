import numpy as np

def shuffle_data(X, y, seed=None):
    # Your code here
    np.random.seed(seed)

    index_array = np.random.permutation(X.shape[0])
    return (X[index_array] , y[index_array])
    pass