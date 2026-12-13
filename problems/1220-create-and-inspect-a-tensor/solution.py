import torch

def make_tensor():
    """Return a 2x3 float32 tensor [[1, 2, 3], [4, 5, 6]]."""
    # TODO
    x = [[1, 2, 3], [4, 5, 6]]
    return torch.as_tensor(x , dtype = torch.float32)
    pass
