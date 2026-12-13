import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 12.8420, "longitude": 80.1549, "current_weather": True}

try:
    r = requests.get(url, params=params, timeout=10)
    r.raise_for_status()
    data = r.json()
    print(data["current_weather"]["temperature"])
except requests.exceptions.HTTPError as e:
    print("Server error:", e)
except requests.exceptions.ConnectionError:
    print("can't reach the site")
