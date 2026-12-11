import pandas as pd
import matplotlib.pyplot as plt

def analyze_weather(df):
    averages = (
        df.groupby("city")["temperature"]
        .mean()
        .reset_index()
    )
    averages = averages.sort_values(by="temperature",ascending=False)

    print("\n Average Temperature by City: ")
    print(averages.to_string(index=False))

    warmest_city = averages.iloc[0]
    print(
        f"\nWarmest city: {warmest_city['city']} "
        f"({warmest_city['temperature']:.2f} °C)"
    )

    return averages

def plot_weather(averages):

    plt.figure(figsize=(9, 5))

    plt.bar(
        averages["city"],
        averages["temperature"]
    )

    plt.title("Average Temperature Comparison")
    plt.xlabel("City")
    plt.ylabel("Average Temperature (°C)")

    plt.tight_layout()
    plt.savefig("output/avg_temperature.png")
    plt.show()

def plot_daily(df):
    plt.figure(figsize=(9, 5))
    for city, group in df.groupby("city"):
        plt.plot(group["dates"], group["temperature"], marker="o", label=city)
    plt.title("Daily Mean Temperature, Past 7 Days")
    plt.xlabel("Date")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("output/daily_temperature.png")
    plt.show()

