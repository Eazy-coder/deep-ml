import numpy as np
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    return np.sum(abs(x - y) ** 2 for x,y in zip(a,b)) ** (1/2)
    pass
