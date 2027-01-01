import numpy as np

def batch_iterator(X, y=None, batch_size=64):
    # Your code here
    if y is None:
        l =  [[X[batch_size*i: batch_size*(i+1)].tolist()] for i in range(len(X) // batch_size)]
    
        rem = len(X) % batch_size
        last_batch = len(X) // batch_size

        if rem:
            l.append([X[batch_size*(last_batch):].tolist()])
        return l


    l =  [[X[batch_size*i: batch_size*(i+1)].tolist(),y[batch_size*i: batch_size*(i+1)].tolist()] for i in range(len(X) // batch_size)]
    
    rem = len(X) % batch_size
    last_batch = len(X) // batch_size

    if rem:
        l.append([X[batch_size*(last_batch):].tolist(),y[batch_size*(last_batch):].tolist()])

    return l     
    pass