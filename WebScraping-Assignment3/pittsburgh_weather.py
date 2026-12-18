import requests
import pandas as pd

url = "https://api.weather.gov/points/40.4406,-79.9959"

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
        forecast_url = (data["properties"]["forecast"])
        forecast_response = requests.get(forecast_url, timeout=10)

        if forecast_response.status_code == 200:
            forecast = forecast_response.json()
            periods = (forecast["properties"]["periods"])
            weather_data = []

            for period in periods:
                record = {
                    "Period": period["name"],
                    "Temperature": period["temperature"],
                    "WindSpeed": period["windSpeed"],
                    "WindDirection": period["windDirection"],
                    "Forecast": period["shortForecast"]
                }
                weather_data.append(record)

            df = pd.DataFrame(weather_data)
            print(df)
            print("Average Temperature:", df["Temperature"].mean())
            print("Max Temperature:", df["Temperature"].max())
            print("Min Temperature:", df["Temperature"].min())

            df.to_csv("PittsburghWeather.csv", index=False)
        
        else:
            print("Error:", forecast_response.status_code)

except requests.exceptions.RequestException as error:
    print("Connection error:", error)
    
