import requests
from datetime import datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt
import os
# Calculate dates
today = datetime.now()
week_ago = today - timedelta(days=7)

# Format dates for API
start_date = week_ago.strftime('%Y-%m-%d')
end_date = today.strftime('%Y-%m-%d')

# Prepare API request
url = (
    "https://archive-api.open-meteo.com/v1/era5?"
    f"latitude=52.52&longitude=13.41"
    f"&start_date={start_date}"
    f"&end_date={end_date}"
    "&hourly=temperature_2m"
)

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    if 'hourly' not in data or 'temperature_2m' not in data['hourly'] or 'time' not in data['hourly']:
        raise KeyError("Expected data fields 'hourly', 'temperature_2m', or 'time' are missing in the response.")

    hourly_data = data['hourly']

    df = pd.DataFrame({
        'date': hourly_data['time'],
        'temperature': hourly_data['temperature_2m']
    })

    df['date'] = pd.to_datetime(df['date'])

    plt.figure(figsize=(10, 6))
    plt.plot(df['date'], df['temperature'], label='Temperature')
    plt.xlabel('Date')
    plt.ylabel('Temperature (°C)')
    plt.title('Temperature over Time')
    plt.legend()
    plt.tight_layout()
    plt.show()
    
    if not os.path.exists('weather_data'):
        os.makedirs('weather_data')
    df.to_csv('weather_data/weather_data.csv', index=False)

except (requests.RequestException, KeyError, ValueError) as e:
    print(f"An error occurred while fetching or processing weather data: {e}")