import os
import argparse
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")

def list_calls(limit: int = 10):
    if not VAPI_API_KEY:
        print("❌ Error: VAPI_API_KEY not found in environment.")
        return

    url = f"https://api.vapi.ai/call?limit={limit}"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}"
    }

    print(f"Fetching last {limit} calls from Vapi...")
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            calls = response.json()
            if not calls:
                print("No calls found in your Vapi logs.")
                return
                
            print("\n========================= Recent Calls =========================")
            print(f"{'Call ID':<38} | {'Status':<12} | {'Duration':<8} | {'Customer Number'}")
            print("-" * 80)
            
            for call in calls:
                call_id = call.get("id")
                status = call.get("status", "N/A")
                duration = f"{call.get('duration', 0.0):.1f}s" if call.get('duration') else "N/A"
                customer_no = call.get("customer", {}).get("number", "Unknown")
                print(f"{call_id:<38} | {status:<12} | {duration:<8} | {customer_no}")
            print("================================================================")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="List recent calls from Vapi.")
    parser.add_argument(
        "--limit", 
        type=int, 
        default=10,
        help="Number of call logs to fetch (default: 10)"
    )
    args = parser.parse_args()
    list_calls(args.limit)
