import numpy as np
def final_grade(scores, weights):
    # scores: one per piece of work, e.g. [80, 90, 70]
    # weights: how much each one counts, e.g. [20, 30, 50]
    # return one final grade
    w_sum = 0
    sum = 0

    w_sum = np.sum(weights)
    sum = np.sum([weights[i]*scores[i] for i in range(len(scores))])
    return sum*1.0 / w_sum
    pass
