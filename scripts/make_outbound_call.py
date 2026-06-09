import os
import argparse
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")
VAPI_ASSISTANT_ID = os.getenv("VAPI_ASSISTANT_ID")
VAPI_PHONE_NUMBER_ID = os.getenv("VAPI_PHONE_NUMBER_ID")
DEFAULT_TO_NUMBER = os.getenv("TWILIO_TO_NUMBER")

def make_vapi_call(recipient_number: str):
    if not VAPI_API_KEY:
        print("Error: VAPI_API_KEY not found in environment configurations.")
        return

    if not VAPI_ASSISTANT_ID or not VAPI_PHONE_NUMBER_ID:
        print("Error: VAPI_ASSISTANT_ID or VAPI_PHONE_NUMBER_ID not configured.")
        return

    if not recipient_number:
        print("Error: Recipient phone number not specified. Use --to or set TWILIO_TO_NUMBER in .env.")
        return

    url = "https://api.vapi.ai/call/phone"
    
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "phoneNumberId": VAPI_PHONE_NUMBER_ID,
        "assistantId": VAPI_ASSISTANT_ID,
        "customer": {
            "number": recipient_number
        }
    }
    
    print(f"Triggering Vapi outbound call to {recipient_number}...")
    try:
        response = requests.post(url, headers=headers, json=payload)
        
        if response.status_code in [200, 201]:
            call_data = response.json()
            print("🎉 SUCCESS! Call successfully initiated.")
            print(f"Call ID: {call_data.get('id')}")
            print(f"Status: {call_data.get('status')}")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Trigger an outbound Vapi call.")
    parser.add_argument(
        "--to", 
        type=str, 
        default=DEFAULT_TO_NUMBER,
        help="Recipient phone number (E.164 format, e.g. +1234567890)"
    )
    args = parser.parse_args()
    make_vapi_call(args.to)
