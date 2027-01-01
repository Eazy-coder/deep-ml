import math
import numpy as np

def single_neuron_model(features: list[list[float]], labels: list[int], weights: list[float], bias: float) -> (list[float], float):
    # Your code here
    probabilities = []
    mse = 0
    l = []

    for i in range(len(features)):
        l1 = 0
        for j in range(len(weights)):
            l1 += weights[j]*features[i][j]
        
        l.append(l1 + bias)


    for i in range(len(features)):
        l_out = l[i]

        probabilities.append(round(1.0 / (1 + math.exp(-1*l_out)),4))
        
        mse += (probabilities[i] - labels[i]) ** 2


    mse = round(mse / len(labels),4)
    
    return probabilities, mse