import requests

url = "http://localhost:11434/api/generate"

body = {
    "model": "qwen3:1.7b",
    "prompt": "give a short riddle",
    "stream": False,
}

try:
    r = requests.post(url, json=body, timeout=120)
    r.raise_for_status()
    data = r.json()
    print(data["response"])
except requests.exceptions.HTTPError as e:
    print("Server error:", e)
    print(r.text)
except requests.exceptions.ConnectionError:
    print("Ollama is not running")
