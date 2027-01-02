
import numpy as np

def rmse(y_true, y_pred):
    # Write your code here
    if y_true.shape != y_pred.shape or len(y_true)==0:
        raise ValueError
    
    n = y_true.shape[0]

    if len(y_true.shape) > 1:
        n *= y_true.shape[1]
    
    rmse_res = (np.sum([(y_true[i] - y_pred[i]) ** 2 for i in range(len(y_true))])*1.0/n) ** (1/2)

    return round(rmse_res,3)
