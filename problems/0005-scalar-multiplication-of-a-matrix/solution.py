def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    ans = [[scalar*matrix[j][i] for i in range(len(matrix[j]))] for j in range(len(matrix))]
    return ans
    pass