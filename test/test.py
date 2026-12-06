import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from benford import get_cities, test_benford
from T1 import count_first_digits_population
from T3 import count_difference_cities, count_first_digits_difference_cities
from T4 import spatial_and_demographic_characteristics, count_first_digits_spatial_and_demographic_characteristics

country = 'Україна'

cities = get_cities(country)
print('Населені пункти:')
print(cities.to_string(index=False))

print('Частота першої цифри населення:')
print(count_first_digits_population(country))

print('Аналіз різниць чисельності населення між парами міст')
print(count_difference_cities(country))
print('Частота першої цифри різниць чисельності населення між парами міст')
print(count_first_digits_difference_cities(country))

print('Аналіз спільної просторово-демографічної характеристики міст')
print(spatial_and_demographic_characteristics(country))
print('Частота першої цифри спільної просторово-демографічної характеристики міст')
print(count_first_digits_spatial_and_demographic_characteristics(country))

print('Перевірка гіпотези про відповідність закону Бенфорда')
print('Для першої цифри населення')
print('Висновок: ', test_benford(count_first_digits_population(country))[2])
print('Таблиця:')
print(test_benford(count_first_digits_population(country))[3])

print('Для першої цифри різниць чисельності населення між парами міст')
print('Висновок: ', test_benford(count_first_digits_difference_cities(country))[2])
print('Таблиця:')
print(test_benford(count_first_digits_difference_cities(country))[3])

print('Для першої цифри спільної просторово-демографічної характеристики міст')
print('Висновок: ', test_benford(count_first_digits_spatial_and_demographic_characteristics(country))[2])
print('Таблиця:')
print(test_benford(count_first_digits_spatial_and_demographic_characteristics(country))[3])