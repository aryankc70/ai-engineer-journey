import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os

today = datetime.today()
week_ago = today - timedelta(days=7)

start_date = week_ago.strftime("%Y-%m-%d")
end_date = today.strftime("%Y-%m-%d")

url = f"https://api.open-meteo.com/v1/forecast?latitude=40.712776&longitude=-74.005974&start_date={start_date}&end_date={end_date}&daily=temperature_2m_max,temperature_2m_min"
response = requests.get(url)
data = response.json()

daily_data = data["daily"]

df = pd.DataFrame({
    "Date" : daily_data["time"],
    "Maximum Temperature" : daily_data["temperature_2m_max"],
    "Minimum Temperature" : daily_data["temperature_2m_min"]
})

df["Date"] = pd.to_datetime(df["Date"])
df["Average Temperature"] = (df["Maximum Temperature"]+df["Minimum Temperature"])/2

plt.figure(figsize=(10,6))
plt.plot(df["Date"],df["Maximum Temperature"],'r--o',label = "Max")
plt.plot(df["Date"],df["Minimum Temperature"],'b--o',label = "Min")
plt.plot(df["Date"],df["Average Temperature"],'y--o',label = "Avg")

plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('New Weather - Past Week')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xticks(rotation=45)
plt.tight_layout()

# 5. Save everything
if not os.path.exists('data of NY'):
    os.makedirs('data of NY')

plt.savefig('data of NY/weather_chart_NY.png')
df.to_csv('data of NY/NY_weather.csv', index=False)

print(f"Average temperature: {df['Average Temperature'].mean():.1f}°C")
print("Files saved in 'data' folder")



