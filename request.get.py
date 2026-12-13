import requests

r = requests.get("https://httpbin.org/get")
print(r.status_code)
print(r.text)
r = requests.get("https://httpbin.org/get", params={"name": "Mohan", "age": 18})
print(r.url)
print(r.json()["args"])
