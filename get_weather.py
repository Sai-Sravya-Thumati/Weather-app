# weather_app.py
# Simple command-line weather app using OpenWeatherMap API

import requests

def get_weather(city_name, api_key):
    """Fetch and display weather details for a given city."""
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {"q": city_name, "appid": api_key, "units": "metric"}
    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()
        print(f"\n🌍 City: {data['name']}, {data['sys']['country']}")
        print(f"🌡️ Temperature: {data['main']['temp']}°C")
        print(f"☁️ Weather: {data['weather'][0]['description'].title()}")
        print(f"💨 Wind Speed: {data['wind']['speed']} m/s")
        print(f"💧 Humidity: {data['main']['humidity']}%")
    else:
        print("\n❌ City not found or invalid API key.")

if __name__ == "__main__":
    print("=== 🌤️ Weather App ===")
    city = input("Enter city name: ")
    api_key = input("Enter your OpenWeatherMap API key: ")
    get_weather(city, api_key)
