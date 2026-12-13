import requests

r = requests.get("https://httpbin.org/status/404")
print(r.status_code)
print(r.ok)
