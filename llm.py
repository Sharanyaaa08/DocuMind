
import requests

def ask_qwen(prompt):
    url = "http://localhost:11434/api/chat"

    data = {
        "model": "qwen3:4b",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    response = requests.post(url, json=data)
    response.raise_for_status()

    result = response.json()

    return result["message"]["content"]

