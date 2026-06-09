import os
import argparse
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")

def get_last_active_call_id() -> str:
    """Helper to fetch the ID of the most recent active call"""
    if not VAPI_API_KEY:
        return ""
    
    url = "https://api.vapi.ai/call?limit=10"
    headers = {"Authorization": f"Bearer {VAPI_API_KEY}"}
    
    try:
        response = requests.get(url, headers=headers)
        if response.status_code == 200:
            calls = response.json()
            for call in calls:
                if call.get("status") in ["ringing", "in-progress"]:
                    return call.get("id")
    except Exception:
        pass
    return ""

def end_call(call_id: str):
    if not VAPI_API_KEY:
        print("❌ Error: VAPI_API_KEY not found in environment.")
        return

    target_id = call_id
    if not target_id:
        print("No Call ID provided. Looking for active calls...")
        target_id = get_last_active_call_id()
        if not target_id:
            print("❌ No active calls (ringing/in-progress) found.")
            return

    url = f"https://api.vapi.ai/call/{target_id}/end"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}"
    }

    print(f"Sending end-call request for Call ID: {target_id}...")
    try:
        response = requests.post(url, headers=headers)
        if response.status_code in [200, 201]:
            print("🎉 SUCCESS! Call ended successfully.")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Terminate an active Vapi call.")
    parser.add_argument(
        "--id", 
        type=str, 
        default=None,
        help="Call ID to terminate (if omitted, attempts to find and end any active call)"
    )
    args = parser.parse_args()
    end_call(args.id)
