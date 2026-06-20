import requests
import os

TOGETHER_API_KEY = os.getenv("TOGETHER_API_KEY")  # Set this in your .env

def get_response(prompt):
    headers = {
        "Authorization": f"Bearer {TOGETHER_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "mistralai/Mistral-7B-Instruct-v0.1",
        "prompt": prompt,
        "max_tokens": 200,
        "temperature": 0.7
    }

    response = requests.post("https://api.together.xyz/v1/completions", json=payload, headers=headers)
    return response.json()["choices"][0]["text"].strip()
