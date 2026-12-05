import numpy as np
def minor(matrix: list[list[int|float]] , i: int , j: int) -> list[list[int|float]] : 

    A = []

    for k1 in range(4):
        p = []
        for k2 in range(4):
            if k1 != i and k2 != j : 
                p.append(matrix[k1][k2])
        
        if(len(p)):
          A.append(p)
    
    return A

def determinant_4x4(matrix: list[list[int|float]]) -> float:
    # Your recursive implementation here
    ans = 0
    for i in range(4):
        ans += ((-1) ** i )* matrix[0][i] * 1.0 * np.linalg.det(minor(matrix , 0 , i))
    
    return ans
    pass