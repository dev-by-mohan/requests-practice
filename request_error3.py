import requests

try:
    r = requests.get("https://httpbin-wrong-name.org/get")
    r.raise_for_status()
    print("Success")
except requests.exceptions.HTTPError:
    print("Not found")
except requests.exceptions.ConnectionError:
    print("can't reach the site")
