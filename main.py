import requests
import os
from dotenv import load_dotenv



load_dotenv()

API_KEY = os.getenv("API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
        "lang": "en"
    }

    response = requests.get(BASE_URL, params=params)
    
    if response.status_code != 200:
        return None

    data = response.json()
    return {
        "city": data["name"],
        "temperature": data["main"]["temp"],
        "description": data["weather"][0]["description"]
    }


def main():
    city = input("Enter city name: ")

    weather = get_weather(city)

    if weather:
        print(f"\nWeather in {weather['city']}")
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Description: {weather['description']}")
    else:
        print("City not found or API error.")


if __name__ == "__main__":
    main()

