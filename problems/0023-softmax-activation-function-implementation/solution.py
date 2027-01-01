import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    ans = []
    sum = 0

    for sc in scores:
        sum = 0
        for sc1 in scores:
            sum += math.exp(min(sc1 - sc , 20)) 
        ans.append(1.0 / sum)
    

    return ans        
    pass