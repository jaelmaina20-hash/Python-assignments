# Coding Challenge: Build a Weather Application
# Objective:
# Create a command-line weather application that retrieves and displays the current weather information for a given city.
# Requirements:
# API Access: Use a public weather API like OpenWeatherMap or WeatherAPI.
# User Input: Allow the user to input a city name.
# API Request: Make a GET request to the API to retrieve weather data for the given city.
# Data Handling: Parse the JSON response to extract relevant information (e.g., temperature, weather description, humidity, etc.).
# Output: Display the weather information in a readable format.
# Error Handling: Handle errors gracefully, such as invalid city names or API request failures.
# Bonus Tasks:
# Multiple Cities: Allow the user to input multiple city names and display the weather for each.
# Unit Conversion: Provide options to display temperatures in Celsius or Fahrenheit.

import requests

API_KEY = "22957262dcbb690ca0eb0216fc3a2329"

city = input("Enter city: ")

unit = input("Choose unit (1=Celsius, 2=Fahrenheit): ")
units = "metric" if unit == "1" else "imperial"
symbol = "°C" if unit == "1" else "°F"

extra = input("Show (1=Humidity, 2=Description): ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units={units}"
response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("\nCity:", city.title())
    print("Temperature:", data["main"]["temp"], symbol)

    if extra == "1":
        print("Humidity:", data["main"]["humidity"], "%")
    else:
        print("Description:", data["weather"][0]["description"].title())
else:
    print("City not found.")