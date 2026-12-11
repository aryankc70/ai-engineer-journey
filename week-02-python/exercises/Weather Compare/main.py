from collect_weather_data import collect_weather
from analyze_weather import analyze_weather,plot_weather,plot_dailykath
import os

def main():

    cities = []
    while len(cities) < 3:
        city = input(f"Enter city {len(cities) + 1}: ").strip()
        if not city:
            print("Please type a city name.")
            continue
        if city.lower() in [c.lower() for c in cities]:
            print("You already entered that city.")
            continue
        cities.append(city)

    days = 7

    weather_df = collect_weather(cities, days)

    if weather_df.empty:
        print("No weather data available.")
        return
    
    os.makedirs("output", exist_ok=True)
    weather_df.to_csv("output/weather.csv", index=False)

    print("\nCollected Weather Data:")
    print(weather_df.to_string(index=False))

    averages = analyze_weather(weather_df)

    plot_weather(averages)
    plot_daily(weather_df)

if __name__ == "__main__":
    main()