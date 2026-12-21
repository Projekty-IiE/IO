import pandas as pd
import numpy as np

def load_data(path, sheet_name=0):
    D = pd.read_excel(path, sheet_name=sheet_name, index_col=0).to_numpy(dtype=float)
    np.fill_diagonal(D, 0)
    return D

def tour_length(tour, d) :
    distance = 0
    for i in range(1,len(tour)):
        distance += d[tour[i-1],tour[i]]
    distance += d[tour[-1], tour[0]]

    return distance
