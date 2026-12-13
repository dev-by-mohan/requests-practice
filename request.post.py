import requests

r = requests.post(
    "https://httpbin.org/post",
    json={"title": "Learn requests", "done": False, "priority": 1},
)
print(r.status_code)
print(r.json()["json"]["title"])
