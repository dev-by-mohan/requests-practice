import requests


r = requests.get("https://httpbin.org/status/404")
r.raise_for_status()
print("this line never runs")
