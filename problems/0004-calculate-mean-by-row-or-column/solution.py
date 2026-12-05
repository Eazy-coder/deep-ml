import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    means = []
    sum = 0 

    for i in range(len(matrix)):
        sum = 0
        for j in range(len(matrix[i])):
            if mode == 'row':
                sum += matrix[i][j]
        if mode == 'row':
            means.append(sum / len(matrix[i])*1.0)
    
    for i in range(len(matrix[0])):
        sum = 0
        for j in range(len(matrix)):
            if mode == 'column':
                sum += matrix[j][i]

        if mode == 'column':  
            means.append(sum / len(matrix)*1.0)

    return means