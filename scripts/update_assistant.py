import os
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_ASSISTANT_ID = os.getenv("VAPI_ASSISTANT_ID")

def update_assistant():
    if not VAPI_API_KEY or not VAPI_ASSISTANT_ID:
        print("❌ Error: VAPI_API_KEY or VAPI_ASSISTANT_ID not found in environment.")
        return

    # Dynamically find the system prompt file path
    current_dir = os.path.dirname(os.path.dirname(__file__))
    prompt_path = os.path.join(current_dir, "app", "agents", "system_prompt.txt")
    
    if not os.path.exists(prompt_path):
        print(f"❌ Error: System prompt file not found at {prompt_path}")
        return

    print(f"Reading prompt file: {prompt_path}...")
    with open(prompt_path, "r", encoding="utf-8") as f:
        system_prompt = f.read()

    url = f"https://api.vapi.ai/assistant/{VAPI_ASSISTANT_ID}"
    
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    # We update the model configurations, name, and greeting
    payload = {
        "name": "Hot Chicken AI Voice Assistant",
        "firstMessage": "Thanks for calling Hot Chicken Co.! This is Sam speaking, how can I help you feel the heat today?",
        "model": {
            "provider": "openai",
            "model": "gpt-4o-mini",
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                }
            ]
        },
        "backgroundDenoisingEnabled": True,
    }
    
    print(f"Updating Vapi Assistant {VAPI_ASSISTANT_ID} with the system prompt...")
    try:
        response = requests.patch(url, headers=headers, json=payload)
        
        if response.status_code == 200:
            resp_data = response.json()
            print("🎉 SUCCESS! Vapi Assistant successfully updated.")
            print(f"Name: {resp_data.get('name')}")
            print(f"Model: {resp_data.get('model', {}).get('model')}")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    update_assistant()
