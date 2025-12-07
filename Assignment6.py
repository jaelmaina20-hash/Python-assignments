# Coding Challenge: Creating a Weather Service with JSON and XML
# Objective:
# The objective of this coding challenge is to create a simple weather service that provides weather data in both JSON and XML formats.
# Requirements:
# Weather Data Source:
# Create a simple Python script that simulates weather data for different cities. The data should include temperature, humidity, and weather conditions (e.g., sunny, cloudy, rainy).
# JSON and XML Endpoints:
# Create two functions that return weather data in JSON and XML formats respectively.
# XML Schema:
# Define an XML schema for the weather data.
# Steps:
# Generate Weather Data:
# Write a function to generate random weather data for a list of predefined cities.
# Format Data as JSON:
# Write a function to convert the weather data to JSON format.
# Format Data as XML:
# Write a function to convert the weather data to XML format.
# Define XML Schema:
# Write an XML schema for the weather data.

import random
import json
import xml.etree.ElementTree as ET

CITIES = ["Nairobi", "Kisumu", "Mombasa", "Nakuru", "Eldoret"]
CONDITIONS = ["Sunny", "Cloudy", "Rainy", "Stormy", "Windy", "Clear"]

def weather():
    weather_data = {}
    for city in CITIES:
        weather_data[city] = {
            "temperature": random.randint(15, 35),
            "humidity": random.randint(30, 90),
            "condition": random.choice(CONDITIONS)
        }
    return weather_data

def to_json(weather_data):
    return json.dumps(weather_data, indent=4)

def to_xml(weather_data):
    root = ET.Element("WeatherReport")

    for city, data in weather_data.items():
        c = ET.SubElement(root, "City", name=city)

        t = ET.SubElement(c, "Temperature")
        t.text = str(data["temperature"])

        h = ET.SubElement(c, "Humidity")
        h.text = str(data["humidity"])

        cond = ET.SubElement(c, "Condition")
        cond.text = data["condition"]

    return ET.tostring(root, encoding="unicode")

# Demo usage
weather = weather()
print("JSON Output:")
print(to_json(weather))

print("\nXML Output:")
print(to_xml(weather))
