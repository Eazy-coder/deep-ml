import numpy as np

def to_categorical(x, n_col=None):
    # Your code here
    x = np.asarray(x, dtype=int)

    if n_col is None:
        n_col = np.max(x) + 1

    y = np.zeros((len(x), n_col))
    y[np.arange(len(x)), x] = 1

    return y
    pass