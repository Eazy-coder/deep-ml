
import numpy as np

def gini_impurity(y):
    """
    Calculate Gini Impurity for a list of class labels.

    :param y: List of class labels
    :return: Gini Impurity rounded to three decimal places
    """
    p_0 = np.sum([y[i] == 0 for i in range(len(y))]) / len(y)
    p_1 = np.sum([y[i] == 1 for i in range(len(y))]) / len(y)
    p_2 = np.sum([y[i] == 2 for i in range(len(y))]) / len(y)
    val = 1 - (p_0**2 + p_1**2 + p_2**2)
    pass
    return round(val,3)