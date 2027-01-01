import numpy as np
def standout(score, class_scores):
    # score: one student's mark
    # class_scores: every mark in their class, theirs included
    # return how unusual it is: 0 = average, positive = above
    z_score = (score - np.mean(class_scores)) / np.std(class_scores)
    return z_score
    pass
