import pandas as pd, numpy as np
from scipy.stats import chi2 as chi2_c

df = pd.read_csv('Europes_Top100.csv')

def first_digits(n):
    return int(f"{n:e}"[0])

def get_cities(country):
    c_df = df[df['Country Name'] == country].copy()
    c_df['First Digit Population'] = c_df['Population'].apply(first_digits)
    return c_df[['Settlement', 'Population', 'Latitude', 'Longitude', 'First Digit Population']]

def count_first_digits(n):
    n = np.asarray(n, dtype=float)
    n = n[n > 0]
    first_d = pd.Series([first_digits(i) for i in n])
    counts = first_d.value_counts().reindex(range(1, 10), fill_value=0).sort_index()
    return counts

def test_benford(counts):
    fact = counts.reindex(range(1, 10), fill_value=0).to_numpy()
    N = fact.sum()
    expected = N * np.log10(1 + 1/np.arange(1, 10))
    chi2 = np.sum(((fact - expected)**2) / expected)
    critical_value = chi2_c.ppf(1-0.05, 8)
    if chi2 > critical_value:
        ans = 'Не відповідає закону Бенфорда'
    else: 
        ans = 'Є відповідність закону Бенфорда'
    benf_table = pd.DataFrame({'Фактично': counts.to_numpy(), 'Очікувано': expected}, index=list(range(1, 10)))
    return chi2, critical_value, ans, benf_table