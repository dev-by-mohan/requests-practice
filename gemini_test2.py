import os
import requests

key = os.environ["GEMINI_API_KEY"]
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent"
headers = {"x-goog-api-key": key, "Content-Type": "application/json"}


def ask(question):
    body = {"contents": [{"parts": [{"text": question}]}]}
    try:
        r = requests.post(url, headers=headers, json=body, timeout=60)
        r.raise_for_status()
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except requests.exceptions.Timeout:
        return "The server took too long. Try again."
    except requests.exceptions.HTTPError as e:
        return f"Server error: {e}"
    except requests.exceptions.ConnectionError:
        return "Can't reach the site."


def save(question, answer):
    with open("chat_log.txt", "a", encoding="utf-8") as f:
        f.write(f"Q: {question}\nA: {answer}\n\n")


while True:
    question = input("Ask (or type quit): ")
    if question == "quit":
        break
    answer = ask(question)
    print(answer)
    save(question, answer)
