import numpy as np

def accuracy_score(y_true, y_pred):
    # Your code here
    correct = np.sum([y_true[i] == y_pred[i] for i in range(len(y_true))])
    return (correct*1.0/ len(y_true))
    pass