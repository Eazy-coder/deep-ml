import numpy as np
def phi_corr(x: list[int], y: list[int]) -> float:
    """
    Calculate the Phi coefficient between two binary variables.

    Args:
    x (list[int]): A list of binary values (0 or 1).
    y (list[int]): A list of binary values (0 or 1).

    Returns:
    float: The Phi coefficient rounded to 4 decimal places.
    """
    # Your code here
    n = np.zeros([2,2])
    for i in range(2):
        for j in range(2):
            n[i][j] = np.sum([1 for a,b in zip(x,y) if a == i and b == j])
    
    denom = ((n[1][1] + n[1][0])*(n[0][0] + n[0][1])*(n[0][1] + n[1][1])*(n[0][0] + n[1][0]))
    if denom == 0:
        return 0.0
    val = (n[1][1]*n[0][0] - n[1][0]*n[0][1]) / (((n[1][1] + n[1][0])*(n[0][0] + n[0][1])*(n[0][1] + n[1][1])*(n[0][0] + n[1][0])) ** (1/2))
    pass
    return round(val,4)