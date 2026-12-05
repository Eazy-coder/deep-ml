import numpy as np
def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    eigenvalues,v = np.linalg.eig(np.array(matrix))
    #print(eigenvalues)
    eigenvalues = eigenvalues.real
    
    return eigenvalues