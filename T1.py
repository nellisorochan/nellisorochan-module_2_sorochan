from benford import count_first_digits, get_cities

def count_first_digits_population(country):
    return count_first_digits(get_cities(country)['Population'])