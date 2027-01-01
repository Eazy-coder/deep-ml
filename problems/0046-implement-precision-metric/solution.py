import numpy as np
def precision(y_true, y_pred):
    # Your code here
    TP = np.sum([y_true[i] == y_pred[i] for i in range(len(y_true)) if y_true[i] == 1])
    FP = np.sum([y_true[i] != y_pred[i] for i in range(len(y_true)) if y_true[i] != 1])
    
    if (TP + FP) == 0:
        return 0.0
    
    return TP / (TP + FP)
    pass
