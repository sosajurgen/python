def city_country(city, country):
    """ Formatted City & Country """
    return f'"{city.title()}, {country.title()}"'

city_name = city_country('santiago', 'chile')
print(city_name)

city_name = city_country('marseille', 'spain')
print(city_name)

city_name = city_country('new york', 'united states')
print(city_name)
