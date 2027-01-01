import numpy as np
import math

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here

    sgm = []
    for sc in scores:
        sum = 0
        for sc1 in scores:
            sum += math.exp(min(sc1 - sc , 20))
        sgm.append(math.log(1.0/sum)) 

    return sgm
    pass