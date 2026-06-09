import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000/api"

def test_endpoint(name, method, path, payload=None):
    url = f"{BASE_URL}{path}"
    print(f"Testing {name:.<30} ", end="", flush=True)
    try:
        if method == "GET":
            response = requests.get(url, timeout=10)
        else:
            response = requests.post(url, json=payload, timeout=60)
            
        if response.status_code == 200:
            print("[OK]")
            return response.json()
        else:
            print(f"[FAILED] (Status: {response.status_code})")
            print(f"Response: {response.text}")
            return None
    except Exception as e:
        print(f"[ERROR] ({str(e)})")
        return None

def run_suite():
    print("=== TND/EUR BACKEND INTEGRATION TEST ===\n")
    
    # 1. Indicators
    test_endpoint("Historical Rates", "GET", "/history")
    test_endpoint("All Indicators", "GET", "/indicators")
    test_endpoint("Summary Stats", "GET", "/summary")
    
    # 2. Prediction
    test_endpoint("ML Predictions", "GET", "/prediction")
    test_endpoint("Simulation Mode", "POST", "/prediction/simulate", {
        "horizon": 4,
        "overrides": {"tmm_diff": 0.05, "real_rate": 0.02}
    })
    
    # 3. RAG
    test_endpoint("RAG Status", "GET", "/rag/status")
    print("Testing RAG Assistant (Mistral)... (Might take a while) ", end="", flush=True)
    rag_result = test_endpoint("RAG Assistant", "POST", "/rag/ask/quick", {
        "profile": "importateur",
        "amount_eur": 10000,
        "deadline_days": 30
    })
    
    print("\n=== TEST SUITE COMPLETE ===")

if __name__ == "__main__":
    # Ensure server is running before starting
    run_suite()
