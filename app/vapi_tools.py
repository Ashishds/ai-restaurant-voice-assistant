import logging
from fastapi import APIRouter, Request, HTTPException
from app.services.menu import get_full_menu, format_menu_for_voice
from app.services.order import place_order

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/vapi-tools")
async def handle_vapi_tools(request: Request):
    """
    Unified webhook endpoint to handle Vapi Assistant Tool Calls.
    Vapi sends requests here when the LLM triggers a function/tool.
    """
    try:
        payload = await request.json()
        logger.info(f"Received Vapi Payload: {payload}")

        # Vapi wraps tool call details in a 'message' key
        message = payload.get("message", {})
        msg_type = message.get("type")

        # Verify this is a tool-calls request
        if msg_type != "tool-calls":
            logger.warning(f"Unsupported message type: {msg_type}")
            return {"results": []}

        tool_calls = message.get("toolCalls", [])
        results = []

        # Extract call customer metadata if available
        call_info = message.get("call", {})
        customer_phone = call_info.get("customer", {}).get("number", "Unknown")

        for tool_call in tool_calls:
            tool_id = tool_call.get("id")
            func_data = tool_call.get("function", {})
            func_name = func_data.get("name")
            arguments = func_data.get("arguments", {})

            logger.info(f"Processing tool: {func_name} (ID: {tool_id}) with args: {arguments}")

            result_data = None

            # Tool 1: Get Menu
            if func_name == "get_menu":
                # Returns formatted menu optimized for text-to-speech output
                result_data = {
                    "menu": get_full_menu(),
                    "tts_friendly_summary": format_menu_for_voice()
                }

            # Tool 2: Place Order
            elif func_name == "place_order":
                customer_name = arguments.get("customer_name", "Valued Customer")
                items = arguments.get("items", [])
                
                # If phone number is not supplied in arguments, fallback to call customer number
                phone = arguments.get("phone_number", customer_phone)

                logger.info(f"Placing order for {customer_name} ({phone}) with items: {items}")
                order_result = place_order(
                    customer_name=customer_name,
                    phone_number=phone,
                    items=items
                )
                result_data = order_result

            else:
                logger.warning(f"Unknown function requested: {func_name}")
                result_data = {"error": f"Function '{func_name}' is not supported on this server."}

            results.append({
                "toolCallId": tool_id,
                "result": result_data
            })

        logger.info(f"Returning results to Vapi: {results}")
        return {"results": results}

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}", exc_info=True)
        return {"error": str(e)}
