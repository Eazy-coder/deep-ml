import numpy as np
def linear_regression_normal_equation(X: list[list[float]], y: list[float]) -> list[float]:
    # Your code here, make sure to round
    D = np.transpose(X)

    theta =  np.linalg.inv(D @ np.transpose(D)) @ D @ y
    return theta.tolist()