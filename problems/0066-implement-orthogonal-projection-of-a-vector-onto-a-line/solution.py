import numpy as np
def orthogonal_projection(v, L):
    """
    Compute the orthogonal projection of vector v onto line L.

    :param v: The vector to be projected
    :param L: The line vector defining the direction of projection
    :return: List representing the projection of v onto L
    """
    v1 = np.asarray(v)
    L1 = np.asarray(L)
    return ((v1 @ L1) / (L1 @ L1) * L1).tolist()

    pass
