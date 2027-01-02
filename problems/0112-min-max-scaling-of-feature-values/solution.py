
def min_max(x: list[float]) -> list[float]:
    """
    Perform Min-Max normalization to scale values to [0, 1].
    
    Args:
        x: A list of numerical values
    
    Returns:
        A new list with values normalized to [0, 1]
    """
    # Your code here
    if max(x) == min(x):
        return 0.0
    
    return [(x[i] - min(x)) / (max(x) - min(x)) for i in range(len(x))]

    
    pass