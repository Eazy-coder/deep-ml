import numpy as np
import math

def mae(y_true, y_pred):
    """
    Calculate Mean Absolute Error between two arrays.

    Parameters:
        y_true (numpy.ndarray): Array of true values
        y_pred (numpy.ndarray): Array of predicted values

    Returns:
        float: Mean Absolute Error
    """
    # Your code here
    n = y_true.shape[0]
    if len(y_true.shape) > 1:
        n *= y_true.shape[1]
    errors = np.sum([abs(y_true[i] - y_pred[i]) for i in range(len(y_true))])
    return errors / n
    pass