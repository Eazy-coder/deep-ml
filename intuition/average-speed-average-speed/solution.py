import numpy as np
def average_speed(speeds):
    # speeds: one per leg, in km/h; every leg is the same distance
    # return one speed for the whole trip
    return len(speeds)*1.0 / np.sum([1 / sp for sp in speeds])
    pass
