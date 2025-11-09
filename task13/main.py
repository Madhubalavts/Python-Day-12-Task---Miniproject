import requests
city = "chennai"
url = f"https://api.open-meteo.com/v1/forecast?latitude=51.5072&longitude=-0.1276&current_weather=true"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    print("Weather Data:", data["current_weather"])
else:
    print("Failed to fetch weather data.")
