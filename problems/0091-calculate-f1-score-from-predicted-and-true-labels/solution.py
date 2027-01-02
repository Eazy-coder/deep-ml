import numpy as np
def calculate_f1_score(y_true, y_pred):
    """
    Calculate the F1 score based on true and predicted labels.

    Args:
        y_true (list): True labels (ground truth).
        y_pred (list): Predicted labels.

    Returns:
        float: The F1 score rounded to three decimal places.
    """
    # Your code here

    TP = np.sum([y_true[i] == 1 and y_pred[i] == 1 for i in range(len(y_true))])
    TN = np.sum([y_true[i] == 0 and y_pred[i] == 0 for i in range(len(y_true))])
    FP = np.sum([y_true[i] == 1 and y_pred[i] == 0 for i in range(len(y_true))])
    FN = np.sum([y_true[i] == 0 and y_pred[i] == 1 for i in range(len(y_true))])
    if TP + FP == 0:
        return 0.0
    if TP + FN ==0:
        return 0.0
    P = TP/(TP + FP)
    R = TP/(TP + FN)
    if P + R  == 0:
        return 0.0

    f1 = 2*P*R / (P + R)

    pass
    return round(f1,3)