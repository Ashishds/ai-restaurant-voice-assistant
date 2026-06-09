import uuid
import logging
from typing import List, Dict, Any, Optional
from app.services.menu import get_item_price

logger = logging.getLogger(__name__)

# Mock database to store orders placed during call sessions
ORDERS_DB: Dict[str, Dict[str, Any]] = {}

def calculate_order_total(items: List[Dict[str, Any]]) -> Dict[str, float]:
    """
    Calculates subtotal, tax (NJ sales tax = 6.625%), and total for a list of items.
    Each item should be in the format: {"name": "item name", "quantity": 1, "spice_level": "Mild"}
    """
    subtotal = 0.0
    for item in items:
        price = get_item_price(item.get("name", ""))
        # Default fallback price if item look-up fails
        if price is None:
            logger.warning(f"Could not find price for item: {item.get('name')}. Defaulting to $10.00.")
            price = 10.00
            
        quantity = int(item.get("quantity", 1))
        subtotal += price * quantity
        
    tax_rate = 0.06625  # NJ State Sales Tax
    tax = subtotal * tax_rate
    total = subtotal + tax
    
    return {
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "total": round(total, 2)
    }

def place_order(customer_name: str, phone_number: str, items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Simulates placing an order. Validates items, calculates price, and records the order.
    """
    if not items:
        return {"success": False, "message": "No items found in the order request."}
        
    order_id = str(uuid.uuid4())[:8].upper()
    calculations = calculate_order_total(items)
    
    # Store order detail in memory DB
    order_detail = {
        "order_id": order_id,
        "customer_name": customer_name,
        "phone_number": phone_number,
        "items": items,
        "subtotal": calculations["subtotal"],
        "tax": calculations["tax"],
        "total": calculations["total"],
        "status": "Prepared"
    }
    ORDERS_DB[order_id] = order_detail
    logger.info(f"Order #{order_id} recorded successfully: {order_detail}")
    
    # Generate clean speech summary for the assistant to read back
    speech_items = []
    for item in items:
        spice_info = f" ({item.get('spice_level')})" if item.get("spice_level") else ""
        speech_items.append(f"{item.get('quantity', 1)}x {item.get('name')}{spice_info}")
        
    speech_summary = (
        f"Order successfully placed under order number {order_id} for {customer_name}. "
        f"Items: {', '.join(speech_items)}. "
        f"Your total is ${calculations['total']:.2f}. "
        f"It will be ready for pickup in 15 minutes."
    )
    
    return {
        "success": True,
        "order_id": order_id,
        "total": calculations["total"],
        "speech_summary": speech_summary,
        "order_details": order_detail
    }

def get_order(order_id: str) -> Optional[Dict[str, Any]]:
    """
    Retrieves an order from the database.
    """
    return ORDERS_DB.get(order_id.upper())
