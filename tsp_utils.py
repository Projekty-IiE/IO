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

def swap(s,i,j):
    new_s = s.copy()
    new_s[i], new_s[j] = new_s[j], new_s[i]
    return new_s

def insert(s,i,j):
    new_s = s.copy()
    city = new_s.pop(i)
    new_s.insert(j, city)
    return new_s

def invert(s, i, j):
    return s[:i] + s[i:j + 1][::-1] + s[j+1:]