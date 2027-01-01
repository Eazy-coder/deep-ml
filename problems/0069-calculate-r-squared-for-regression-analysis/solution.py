
import numpy as np

def r_squared(y_true, y_pred):
    # Write your code here
    m1 = np.mean(y_true)

    SS1 = np.sum([(y_true[i]-y_pred[i])**2 for i in range(len(y_true))])
    SS2 = np.sum([(y_true[i]-m1)**2 for i in range(len(y_true))])
    return 1 - SS1/SS2
    pass
