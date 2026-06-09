import os
import argparse
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")

def check_call(call_id: str = None):
    if not VAPI_API_KEY:
        print("❌ Error: VAPI_API_KEY not found in environment.")
        return

    if call_id:
        url = f"https://api.vapi.ai/call/{call_id}"
        print(f"Fetching details for Call ID: {call_id}...")
    else:
        url = "https://api.vapi.ai/call?limit=1"
        print("Fetching details for the most recent call...")

    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}"
    }

    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            if not call_id:
                # If queried list, grab the first element
                if isinstance(data, list) and len(data) > 0:
                    call = data[0]
                else:
                    print("No calls found in this account.")
                    return
            else:
                call = data

            print("\n======= Vapi Call Status =======")
            print(f"Call ID:      {call.get('id')}")
            print(f"Status:       {call.get('status')}")
            print(f"Direction:    {call.get('type')}")
            print(f"Cost:         ${call.get('cost', 0.0):.4f}")
            print(f"Customer No:  {call.get('customer', {}).get('number', 'N/A')}")
            
            if 'endedReason' in call:
                print(f"Ended Reason: {call.get('endedReason')}")
            
            if call.get('recordingUrl'):
                print(f"Recording:    {call.get('recordingUrl')}")
                
            messages = call.get('messages', [])
            if messages:
                print("\n======= Call Transcript Summary (last 5 exchanges) =======")
                # Show recent conversation transcript exchanges
                for msg in messages[-10:]:
                    role = msg.get('role')
                    content = msg.get('message')
                    if role in ['assistant', 'user'] and content:
                        print(f"{role.capitalize()}: {content}")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fetch details of a Vapi call.")
    parser.add_argument(
        "--id", 
        type=str, 
        default=None,
        help="Specific Call ID (omitting fetches the most recent call)"
    )
    args = parser.parse_args()
    check_call(args.id)
