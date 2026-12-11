import requests

def get_weather(lat,lon,days):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": "temperature_2m_mean",
        "forecast_days": days
    }
    try:
        responses = requests.get(url, params=params, timeout=10)
        responses.raise_for_status()
    except requests.RequestException as e:
        print(f"Weather request failed: {e}")
        return None

    data = responses.json()

    dates = data["daily"]["time"]
    temperatures = data["daily"]["temperature_2m_mean"]

    weather = {
        "dates" : dates,
        "temperature" : temperatures
    }

    return weather