import json
import urllib.request

def get_weather(lat, lon):
    url = f"https://open-meteo.com{lat}&longitude={lon}&current_weather=true"
    with urllib.request.urlopen(url, timeout=10) as resp:
        data = json.loads(resp.read().decode())
        current = data["current_weather"]
        print(f"Temperature: {current['temperature']}°C | Wind Speed: {current['windspeed']} km/h")

if __name__ == "__main__":
    # Defaults to New Delhi coordinates if left blank
    lat = input("Latitude (default 28.61): ").strip() or "28.61"
    lon = input("Longitude (default 77.20): ").strip() or "77.20"
    get_weather(lat, lon)
