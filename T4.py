import pandas as pd, numpy as np
from benford import count_first_digits, get_cities
from T3 import upper_matrix

def scale(x):
    x_min = np.min(x)
    x_max = np.max(x)
    if x_min == x_max:
        return np.zeros_like(x)
    return (x - x_min) / (x_max - x_min)

def spatial_and_demographic_characteristics(country):
    cities = get_cities(country)
    names = cities['Settlement'].to_list()
    population = cities['Population'].to_numpy()
    latitude  = cities['Latitude'].to_numpy(dtype=float)
    longitude  = cities['Longitude'].to_numpy(dtype=float)

    A = scale(population)
    y = scale(latitude)
    x = scale(longitude)

    dA = np.abs(A[:, None] - A[None, :])
    dy = np.abs(y[:, None] - y[None, :])
    dx = np.abs(x[:, None] - x[None, :])
    
    distances = np.sqrt(dx**2 + dy**2 + dA**2)
    res = pd.DataFrame(distances, index=names, columns=names)

    return res

def count_first_digits_spatial_and_demographic_characteristics(country):
    return count_first_digits(upper_matrix(spatial_and_demographic_characteristics(country)))