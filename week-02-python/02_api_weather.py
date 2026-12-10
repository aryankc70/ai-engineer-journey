"""
First API Call
Get real weather data using a free weather API
"""
'''
import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(data)

data.keys()

data["current"]

temperature = data["current"]["temperature_2m"]
unit = data["current_units"]["temperature_2m"]
print(f"{temperature}{unit}")
'''
import requests

def get_weather(latitude, longitude):
    respose = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m")
    data = respose.json()
    return data["current"]["temperature_2m"]

paris_temp = get_weather(48.85, 2.35)
london_temp = get_weather(51.50, -0.12)
tokyo_temp = get_weather(35.68, 139.69)

print(f"Paris: {paris_temp}°C")
print(f"London: {london_temp}°C")
print(f"Tokyo: {tokyo_temp}°C")