import requests
import csv
import os

# Store API Key securely (Replace with your actual API key)
API_KEY = "YOUTUBE_API_KEY=your_new_key_here"

# Base URL for OpenWeatherMap
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

# Take city name as input
city = input("Enter city name: ")

# Construct API request URL
url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

# Send request to OpenWeatherMap
response = requests.get(url)

# Check if request was successful
if response.status_code == 200:
    data = response.json()  # Convert response to JSON
    location = data["name"]
    country = data["sys"]["country"]
    temperature = data["main"]["temp"]
    condition = data["weather"][0]["description"]
    humidity = data["main"]["humidity"]
    wind_speed = data["wind"]["speed"]

    # Print Weather Data
    print(f"\n📍 Location: {location}, {country}")
    print(f"🌡️ Temperature: {temperature}°C")
    print(f"☁️ Condition: {condition.capitalize()}")
    print(f"💧 Humidity: {humidity}%")
    print(f"💨 Wind Speed: {wind_speed} m/s")

    # Define CSV file path
    csv_filename = "weather_data.csv"

    # Check if file exists, to write headers only once
    file_exists = os.path.isfile(csv_filename)

    # Open CSV file in append mode
    with open(csv_filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        # Write headers only if file is new
        if not file_exists:
            writer.writerow(["City", "Country", "Temperature (°C)", "Condition", "Humidity (%)", "Wind Speed (m/s)"])

        # Write the weather data to CSV
        writer.writerow([location, country, temperature, condition.capitalize(), humidity, wind_speed])

    print(f"\n✅ Weather data saved to '{csv_filename}' successfully!")

else:
    print(f"❌ Error fetching weather data. (Status Code: {response.status_code})")
    print(f"Message: {response.json().get('message', 'No message available')}")
