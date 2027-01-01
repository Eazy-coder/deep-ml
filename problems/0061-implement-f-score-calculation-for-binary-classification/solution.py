import numpy as np

def f_score(y_true, y_pred, beta):
    """
    Calculate F-Score for a binary classification task.

    :param y_true: Numpy array of true labels
    :param y_pred: Numpy array of predicted labels
    :param beta: Weight of recall relative to precision (beta > 1 favours recall)
    :return: F-Score rounded to three decimal places

    """
    TP = np.sum([y_true[i] == y_pred[i] for i in range(len(y_true)) if y_true[i] == 1])
    FN = np.sum([y_true[i] != y_pred[i] for i in range(len(y_true)) if y_true[i] == 1])
    FP = np.sum([y_true[i] != y_pred[i] for i in range(len(y_true)) if y_true[i] != 1])
    
    if (TP + FN) == 0:
        return 0.0
    
    Recall =  TP / (TP + FN)

    Precision = TP / (FP + TP)

    return round((1 + beta ** 2) * Precision * Recall / ((beta ** 2) * Precision + Recall),4)
    pass
