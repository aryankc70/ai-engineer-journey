
from coordinates import get_coordinates
from weather import get_weather
import pandas as pd

def collect_weather(cities, days):

    all_data = []

    for city in cities:

        coordinates = get_coordinates(city)

        if coordinates is None:
            continue

        lat = coordinates["latitude"]
        lon = coordinates["longitude"]

        weather = get_weather(lat, lon, days)

        if weather is None:
            continue

        # Convert dictionary into DataFrame
        weather = pd.DataFrame(weather)
        weather["dates"] = pd.to_datetime(weather["dates"])

        # Add city name
        weather["city"] = coordinates["name"]

        # Store DataFrame in the list
        all_data.append(weather)

    # Check if list is empty
    if not all_data:
        return pd.DataFrame()

    # Combine all DataFrames
    return pd.concat(all_data, ignore_index=True)
