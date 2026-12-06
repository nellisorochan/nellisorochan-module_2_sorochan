import csv
from collections import defaultdict

source = "allCountries.txt"
output = "Europes_Top100.csv"

europe_codes = {"UA", "BY", "MD", "PL", "CZ", "SK", "HU", "RO", "BG", "GB", "IE", "IS", "NO", "SE", "FI", 
                "DK", "EE", "LV", "LT", "DE", "FR", "NL", "BE", "LU", "AT", "CH", "LI", "MC", "IT", "ES", 
                "PT", "GR", "HR", "SI", "RS", "BA", "ME", "AL", "MK", "MT", "SM", "AD", "VA"}

country_names = {"UA": "Україна", "BY": "Білорусь", "MD": "Молдова", "PL": "Польща", "CZ": "Чехія", "SK": "Словаччина",
                "HU": "Угорщина", "RO": "Румунія", "BG": "Болгарія", "GB": "Велика Британія", "IE": "Ірландія", "IS": "Ісландія",
                "NO": "Норвегія", "SE": "Швеція", "FI": "Фінляндія", "DK": "Данія", "EE": "Естонія", "LV": "Латвія", "LT": "Литва",
                "DE": "Німеччина", "FR": "Франція", "NL": "Нідерланди", "BE": "Бельгія", "LU": "Люксембург", "AT": "Австрія", 
                "CH": "Швейцарія", "LI": "Ліхтенштейн", "MC": "Монако", "IT": "Італія", "ES": "Іспанія", "PT": "Португалія", 
                "GR": "Греція", "HR": "Хорватія", "SI": "Словенія", "RS": "Сербія", "BA": "Боснія і Герцеговина", "ME": "Чорногорія", 
                "AL": "Албанія", "MK": "Північна Македонія", "MT": "Мальта", "SM": "Сан-Марино", "AD": "Андорра",  "VA": "Ватикан"}

countries = defaultdict(list)

with open(source, encoding="utf-8") as f:
    for line in f:
        row = line.rstrip("\n").split("\t")

        if row[8] not in europe_codes:
            continue

        if row[6] != "P" or row[7] == "PPLX":
            continue

        try:
            population = int(row[14])
        except ValueError:
            continue

        if population > 0:
            countries[row[8]].append(row)

with open(output, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)

    writer.writerow(["Rank", "Settlement", "Latitude", "Longitude", "Country Code", "Country Name", "Population"])

    for country in sorted(countries):
        records = sorted(countries[country], key=lambda x: int(x[14]), reverse=True)

        for rank, row in enumerate(records[:100], start=1):
            writer.writerow([rank, row[1], row[4], row[5], row[8], country_names[row[8]], row[14]])

print("Кількість країн:", len(countries))

print("\nКількість населених пунктів за країнами:")

for country in sorted(europe_codes):
    count = min(100, len(countries[country]))
    print(country_names[country], ":", count)