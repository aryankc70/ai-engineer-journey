import requests

def get_coordinates(city):

    url = "https://geocoding-api.open-meteo.com/v1/search"

    param = {
        "name" : city,
        "count" : 10,
        "format" : "json",
        "language" : "en"
    }

    response = requests.get(url,params=param,timeout=10)
    response.raise_for_status()

    data = response.json()

    if "results" not in data or not data["results"]:
        print(f"City {city} not found in Data")
        return None

    city_details = data["results"][0]

    city_coordinates = {
        "name" : city_details["name"],
        "latitude" : city_details["latitude"],
        "longitude" : city_details["longitude"]
    }

    return city_coordinates






