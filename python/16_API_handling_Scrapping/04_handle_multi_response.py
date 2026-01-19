import requests
import xmltodict

def fetch_json_user_data():
    """Fetch user info from JSONPlaceholder (JSON response)"""
    json_url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(json_url)

    if response.status_code == 200:
        user_data = response.json()
        return {
            "name": user_data["name"],
            "email": user_data["email"],
            "city": user_data["address"]["city"]
        }
    else:
        print("❌ Error fetching JSON data:", response.status_code)
        return None

def fetch_xml_weather_data(city_name):
    """Fetch weather data from WeatherAPI (XML response)"""
    api_key = "9d3e805ba27c491c81161603251604"  # 🔁 Replace with your real API key
    url = f"http://api.weatherapi.com/v1/current.xml?key={api_key}&q={city_name}"

    print(f"\n🌐 Requesting weather data from: {url}")  # Debugging

    response = requests.get(url)

    if response.status_code == 200:
        try:
            xml_dict = xmltodict.parse(response.content)
            location = xml_dict['root']['location']
            current = xml_dict['root']['current']

            return {
                "location": location['name'],
                "temp_c": current['temp_c'],
                "condition": current['condition']['text']
            }
        except Exception as e:
            print("❌ Error parsing XML:", e)
            return None
    elif response.status_code == 400:
        print("❌ Invalid city name for weather API.")
        return None
    elif response.status_code == 403:
        print("❌ Unauthorized. Check your API key.")
        return None
    else:
        print("❌ Error fetching weather data:", response.status_code)
        return None

def display_combined_data():
    user = fetch_json_user_data()

    if not user:
        print("❌ User data unavailable.")
        return

    # ✅ Check for fake city and replace with valid one
    city = user['city']
    if city.lower() in ["gwenborough", "wisokyburgh", "bartholomebury"]:
        print(f"⚠️ Placeholder city '{city}' found. Using 'Delhi' instead.")
        city = "Delhi"

    weather = fetch_xml_weather_data(city)

    print("\n📄 User Profile Summary")
    print("-" * 40)
    print(f"Name       : {user['name']}")
    print(f"Email      : {user['email']}")
    print(f"City       : {user['city']}")

    if weather:
        print("\n🌤️ Weather Info")
        print("-" * 40)
        print(f"Location   : {weather['location']}")
        print(f"Temperature: {weather['temp_c']}°C")
        print(f"Condition  : {weather['condition']}")
    else:
        print("\n🌤️ Weather Info: Not Available")

# Run the app
if __name__ == "__main__":
    display_combined_data()
