import os
import requests

key = os.environ["GEMINI_API_KEY"]
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

headers = {"x-goog-api-key": key, "Content-Type": "application/json"}
body = {"contents": [{"parts": [{"text": "give a short riddle"}]}]}

try:
    r = requests.post(url, headers=headers, json=body, timeout=30)
    r.raise_for_status()
    data = r.json()
    print(data)
    print(data["candidates"][0]["content"]["parts"][0]["text"])
except requests.exceptions.HTTPError as e:
    print("Server error:", e)
    print(r.text)
except requests.exceptions.ConnectionError:
    print("can't reach the site")
