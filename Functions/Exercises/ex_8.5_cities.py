def describe_city(city_name,country="mexico"):
    print(f"{city_name.title()} is in {country.title()}")

describe_city('tijuana')
describe_city('guadalajara')
describe_city('san diego','united states')