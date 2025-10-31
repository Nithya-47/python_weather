import requests

# Replace with your own OpenWeatherMap API key
API_KEY = "dceb823312b276876e62d2e824f76d04"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    # Parameters for API request
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"  # for Celsius
    }

    response = requests.get(BASE_URL, params=params)
    data = response.json()

    if response.status_code == 200:
        # Extract data
        city = data['name']
        country = data['sys']['country']
        temp = data['main']['temp']
        weather = data['weather'][0]['description']

        print(f"\n🌤️ Weather in {city}, {country}:")
        print(f"Temperature: {temp}°C")
        print(f"Condition: {weather.capitalize()}")
    else:
        print("\n⚠️ City not found or API error. Please try again.")

def main():
    print("🌦️ Welcome to the Weather App 🌦️")
    while True:
        city = input("\nEnter city name (or type 'exit' to quit): ").strip()
        if city.lower() == 'exit':
            print("👋 Goodbye!")
            break
        elif city:
            get_weather(city)
        else:
            print("⚠️ Please enter a valid city name.")

if __name__ == "__main__":
    main()
