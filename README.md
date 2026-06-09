# 🔥 Restaurant AI Voice Assistant (Vapi Edition)

A professional-grade, high-performance AI voice receptionist for **Hot Chicken Co.** This assistant is designed to handle high call volumes during peak hours (e.g., 5-8 PM) in New Jersey, ensuring zero customer wait time, capturing order details automatically, and maximizing restaurant revenue.

Built with **FastAPI**, **Python**, and integrated with the **Vapi AI Voice Platform**, the assistant engages customers in natural conversation, checks menu availability, structures custom order objects, calculates totals/tax, and registers orders to a pickup database.

---

## 🛠️ Architecture Overview

```mermaid
sequenceDiagram
    autonumber
    actor Customer as 📞 Customer
    participant Vapi as 🤖 Vapi Voice Platform
    participant Backend as ⚡ FastAPI Backend
    
    Customer->>Vapi: Calls restaurant phone number
    Note over Vapi: Vapi TTS/STT Engine<br/>loads system prompt
    Vapi->>Customer: "Thanks for calling Hot Chicken Co.!..."
    Customer->>Vapi: "Can I get combo number 2 with mild spice?"
    Note over Vapi: LLM identifies Tool Call:<br/>'place_order'
    Vapi->>Backend: POST /vapi-tools (tool-calls payload)
    Note over Backend: Calculates price, taxes (NJ 6.625%)<br/>stores order in temporary DB
    Backend-->>Vapi: Return status, order ID, speech summary
    Vapi->>Customer: "I've placed combo number 2 under order ID..."
```

---

## 🚀 Features

*   **Intelligent Conversation**: Powered by `gpt-4o-mini` via Vapi for ultra-low latency, friendly voice flows.
*   **Natural Voice**: Uses ElevenLabs (`Rachel`) for professional, human-like voice synthesis.
*   **Dynamic Custom Webhooks (Server Tools)**: 
    *   `/vapi-tools`: Structured webhook handler processing Vapi function calls dynamically.
    *   `get_menu`: Fetches real-time structured menu, heat levels (Scorchin'!), and voice summaries.
    *   `place_order`: Handles mock checkout, calculates NJ Sales Tax (6.625%), logs the order, and outputs a customer confirmation code.
*   **Production Configurations**: Uses standard settings management via python-dotenv.
*   **Diagnostic Scripts CLI**: Convenient tools for triggering outbound calls, updating system prompts, querying call histories, and terminating active channels.

---

## 📁 Project Structure

```
ai-restaurant-voice-assistant/
├── .env.example                # Key-only environment template (DO NOT commit .env containing secrets)
├── .gitignore                  # Git patterns to exclude virtualenvs, caches, and secrets
├── LICENSE                     # MIT License
├── README.md                   # Complete developer guide
├── requirements.txt            # Python dependencies list
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application initializer & middleware
│   ├── config.py               # Settings validator and loader
│   ├── vapi_tools.py           # Webhook receiver for Vapi Server Tools
│   ├── agents/
│   │   └── system_prompt.txt   # System instructions and personas for Vapi LLM
│   └── services/
│       ├── __init__.py
│       ├── menu.py             # Menu retrieval and lookup engine
│       └── order.py            # Order management, tax calculators, and database simulator
└── scripts/
    ├── make_outbound_call.py   # Trigger outbound Vapi calls to a specific number
    ├── update_assistant.py     # Sync local system_prompt.txt instructions with Vapi
    ├── check_last_call.py      # Output status, transcripts, and costs for the last call
    ├── list_calls.py           # Print tabular summaries of recent calls
    ├── list_numbers.py         # List registered phone numbers on your Vapi dashboard
    └── end_call.py             # Force terminate any active ringing or in-progress calls
```

---

## ⚙️ Setup Instructions

### 1. Prerequisites
Ensure you have **Python 3.9+** and `pip` installed.

### 2. Installation
Clone the repository and install dependencies:
```bash
pip install -r requirements.txt
```

### 3. Environment Configuration
Copy the template configuration file to `.env`:
```bash
cp .env.example .env
```
Fill in the parameters inside `.env` with your credentials:
```env
# Vapi Details
VAPI_API_KEY=your_vapi_api_key
VAPI_ASSISTANT_ID=your_assistant_id
VAPI_PHONE_NUMBER_ID=your_phone_number_id

# Outbound Test Recipient
TWILIO_TO_NUMBER=+1234567890
```
*(Optional: If your assistant uses credentials directly from the Vapi dashboard, you only need to populate VAPI configurations here.)*

---

## 📞 Local Development and Webhook Testing

To expose your local FastAPI endpoints to Vapi, you need a public URL. We recommend using **ngrok**.

### Step 1: Start the FastAPI Server
Launch your Uvicorn server:
```bash
uvicorn app.main:app --reload
```
The server will start on `http://127.0.0.1:8000`.

### Step 2: Run ngrok to Expose the Port
Expose port `8000` to the internet:
```bash
ngrok http 8000
```
Copy the secure forwarding URL (e.g., `https://xxxx.ngrok-free.app`).

### Step 3: Configure Vapi Tools Webhook
1. Copy your ngrok URL and append `/vapi-tools` to it (e.g., `https://xxxx.ngrok-free.app/vapi-tools`).
2. Log into the [Vapi Dashboard](https://dashboard.vapi.ai).
3. Navigate to **Assistants** -> select your assistant -> scroll down to **Tools** (or configure a custom **Server URL**).
4. Paste the full `/vapi-tools` URL.

---

## 🛠️ CLI Script Usage

Execute the utility scripts inside the `scripts/` folder for system testing:

### 1. Synchronize System Prompt
When you make changes to [system_prompt.txt](file:///f:/Profile_project/ai-restaurant-voice-assistant/app/agents/system_prompt.txt), update your assistant's system instructions on Vapi by running:
```bash
python scripts/update_assistant.py
```

### 2. Initiate an Outbound Call
Trigger an outbound call to your configured test phone number:
```bash
python scripts/make_outbound_call.py
```
To dial a custom number, override it via the CLI:
```bash
python scripts/make_outbound_call.py --to +19876543210
```

### 3. Check Recent Call Logs
List your last 10 call logs:
```bash
python scripts/list_calls.py
```

### 4. Fetch Call Details & Transcript
To inspect the status, cost, and a conversation transcript of the last call:
```bash
python scripts/check_last_call.py
```
To view details of a specific call:
```bash
python scripts/check_last_call.py --id YOUR_CALL_ID
```

### 5. Terminate Call
Force terminate any active call:
```bash
python scripts/end_call.py
```
Or target a specific call ID:
```bash
python scripts/end_call.py --id YOUR_CALL_ID
```

---

## 🤝 Support & License
Distributed under the MIT License. See `LICENSE` for details. For issues regarding dashboard management, consult the [Vapi Documentation](https://docs.vapi.ai).
