import pandas as pd, numpy as np
from benford import count_first_digits, get_cities

def count_difference_cities(country):
    cities = get_cities(country)
    names = cities['Settlement'].to_list()
    population = cities['Population'].to_numpy()
    differences = np.abs(population[:, None] - population[None, :])
    res = pd.DataFrame(differences, index=names, columns=names)
    return res

def upper_matrix(m):
    m = np.asarray(m)
    return m[np.triu_indices(len(m), k=1)]

def count_first_digits_difference_cities(country):
    return count_first_digits(upper_matrix(count_difference_cities(country)))