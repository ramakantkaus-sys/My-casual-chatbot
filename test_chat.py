import requests
import sys

def test_chat():
    url = "http://127.0.0.1:8000/chat"
    
    print("--- Starting Chat Testing ---")
    
    # Test 1: Simple greeting
    payload = {"user_input": "Aur bhai kya haal hai?", "session_id": "test_session_1"}
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        print(f"User: {payload['user_input']}")
        print(f"Ramakant: {data['response']}")
    except Exception as e:
        print(f"Error connecting to server: {e}")
        return

    # Test 2: Checking memory/context
    payload = {"user_input": "kuch nahi bas aise hi time pass", "session_id": "test_session_1"}
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        data = response.json()
        print(f"User: {payload['user_input']}")
        print(f"Ramakant: {data['response']}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_chat()
