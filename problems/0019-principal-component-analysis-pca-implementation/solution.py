import numpy as np

def pca(data: np.ndarray, k: int) -> np.ndarray:
    """
    Perform PCA and return the top k principal components.
    
    Args:
        data: Input array of shape (n_samples, n_features)
        k: Number of principal components to return
    
    Returns:
        Principal components of shape (n_features, k), rounded to 4 decimals.
        Each eigenvector's sign is fixed so its first non-zero element is positive.
    """
    # Your code here
    for i in range(data.shape[1]):
        col = data[:,i]
        data[:,i] = (col - np.mean(data[:,i])) / np.std(col)

    eigenvalues , eigenvectors = np.linalg.eigh(np.transpose(data)@data)

    for j in range(eigenvectors.shape[1]):
        f = 0
        for i in range(eigenvectors.shape[0]):
            eigenvectors[j][i] = round(eigenvectors[j][i] , 4)
            if abs(eigenvectors[i,j]) > 1e-10 and eigenvectors[i,j] < 0 and f == 0:
                eigenvectors[:,j] = -1*eigenvectors[:,j]
                f = 1
            
            if abs(eigenvectors[i,j]) > 1e-10 and eigenvectors[i,j] > 0 and f == 0:
                f = 1 
    
    return eigenvectors[:, -k:]
    pass
