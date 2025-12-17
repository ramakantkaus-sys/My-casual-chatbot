import requests
import sys

# Configuration
API_URL = "http://127.0.0.1:8005/chat"  # Using the active port

def main():
    print("---------------------------------------")
    print("🤖 RAMAKANT CHATBOT - Connected")
    print("   (Type 'exit' or 'bye' to quit)")
    print("---------------------------------------")

    session_id = "user_session_1"
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            if not user_input:
                continue
            
            if user_input.lower() in ["exit", "quit", "bye"]:
                print("\nRamakant: Chal bye, baad me milte h. 👋")
                break
                
            # Send to API
            try:
                payload = {"user_input": user_input, "session_id": session_id}
                response = requests.post(API_URL, json=payload)
                response.raise_for_status()
                data = response.json()
                bot_reply = data.get("response", "Error: No response")
                print(f"Ramakant: {bot_reply}")
                
            except requests.exceptions.ConnectionError:
                print("\n❌ Error: Could not connect to Ramakant Server.")
                print("Make sure the backend is running: `uvicorn app.main:app --port 8003`")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}")
                
        except KeyboardInterrupt:
            print("\n\nBye!")
            break

if __name__ == "__main__":
    main()
