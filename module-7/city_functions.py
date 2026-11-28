def city_country(city, country, population=None, language=None):
    result = f"{city}, {country}" #initial result

    if population:
        result += f" - population {population}" #if population is supplied, add to result

    if language:
        result += f", {language}" #if language is supplied, add to result

    return result

print(city_country("Santiago", "Chile"))
print(city_country("Chicago", "United States", 10000))
print(city_country("Paris", "France", 8000, "french"))