import os
import requests
from dotenv import load_dotenv

# Load env file from parent directory
dotenv_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), ".env")
load_dotenv(dotenv_path)

VAPI_API_KEY = os.getenv("VAPI_API_KEY")

def list_phone_numbers():
    if not VAPI_API_KEY:
        print("❌ Error: VAPI_API_KEY not found in environment.")
        return

    url = "https://api.vapi.ai/phone-number"
    headers = {
        "Authorization": f"Bearer {VAPI_API_KEY}"
    }

    print("Fetching phone numbers registered in Vapi...")
    try:
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            numbers = response.json()
            if not numbers:
                print("No configured phone numbers found in your Vapi account.")
                return

            print("\n======================= Vapi Phone Numbers =======================")
            print(f"{'Number ID':<38} | {'Phone Number':<16} | {'Provider':<10}")
            print("-" * 72)
            for num in numbers:
                num_id = num.get("id")
                number = num.get("number", "N/A")
                provider = num.get("provider", "N/A")
                print(f"{num_id:<38} | {number:<16} | {provider:<10}")
            print("==================================================================")
        else:
            print(f"❌ FAILED! Status Code: {response.status_code}")
            print(f"Error Details: {response.text}")
    except Exception as e:
        print(f"❌ Exception occurred: {e}")

if __name__ == "__main__":
    list_phone_numbers()
