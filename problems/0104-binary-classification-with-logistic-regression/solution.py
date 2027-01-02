import numpy as np
import math

def predict_logistic(X: np.ndarray, weights: np.ndarray, bias: float) -> np.ndarray:
    """
    Implements binary classification prediction using Logistic Regression.

    Args:
        X: Input feature matrix (shape: N x D)
        weights: Model weights (shape: D)
        bias: Model bias

    Returns:
        Binary predictions (0 or 1)
    """
    # Your code here
    linear = X@weights + bias
    act = [1/(1 + math.exp(-1*linear[i])) for i in range(len(linear))]

    labels = np.asarray([act[i] >= 0.5 for i in range(len(act))])
    return labels
    
    pass