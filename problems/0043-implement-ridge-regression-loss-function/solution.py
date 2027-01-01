import numpy as np

def ridge_loss(X: np.ndarray, w: np.ndarray, y_true: np.ndarray, alpha: float) -> float:
    # Your code here
    return (1.0 / X.shape[0]) * np.sum([(y_true[i] - X[i].T@w) ** 2 for i in range(len(y_true))]) + alpha * np.sum([(w[i] ** 2) for i in range(len(w))])
    pass
