import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    # Your code here
    standardized_data = np.zeros(data.shape)
    normalized_data = np.zeros(data.shape)
    for i in range(data.shape[1]): 
        standardized_data[: , i] = (data[:, i] - np.ones(data[:,i].shape)*np.mean(data[:,i]))/np.std(data[:,i]) 
        normalized_data[:,i] = (data[:,i] - np.ones(data[:,i].shape)*np.min(data[:,i])) / (np.max(data[:,i]) - np.min(data[:,i]))
    return standardized_data, normalized_data