import numpy as np
def solve_jacobi(A: np.ndarray, b: np.ndarray, n: int) -> list:
    x = np.zeros(b.shape)
    s = b.shape[0]
    #print(s)
    for k in range(n):
        x = [1/A[i,i] * (b[i] - np.sum([A[i,j]*x[j] for j in range(len(A[0])) if j!=i])) for i in range(s)]
    return x