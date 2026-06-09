import requests
import json

url = "http://127.0.0.1:8000/api/ask/quick"
payload = {
    "profile": "importateur",
    "amount_eur": 50000,
    "deadline_days": 45,
    "flexibility_days": 0,
    "additional_context": "Je m'inquiète de la hausse du taux."
}

print(f"Sending request to {url}...")
try:
    response = requests.post(url, json=payload, timeout=60)
    print(f"Status Code: {response.status_code}")
    print("Response JSON:")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))
except Exception as e:
    print(f"Error: {e}")
