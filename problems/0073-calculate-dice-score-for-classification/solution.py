
import numpy as np

def dice_score(y_true, y_pred):
    # Write your code here
    TP = np.sum([y_true[i] == y_pred[i] for i in range(len(y_true)) if y_true[i] == 1])
    FN = np.sum([y_true[i] != y_pred[i] for i in range(len(y_true)) if y_true[i] == 1])
    FP = np.sum([y_true[i] != y_pred[i] for i in range(len(y_true)) if y_true[i] != 1])
    if TP==0:
        return 0.0
    res = 2*TP / (2*TP + FP + FN)
    return round(res, 3)
