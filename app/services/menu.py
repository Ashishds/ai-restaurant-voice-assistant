from typing import Dict, Any, List, Optional

# Structured Menu database representing the Hot Chicken Menu
MENU_DATABASE = {
    "combos": [
        {"id": "1", "name": "#1: 1 Slider", "price": 9.95, "contents": "1 Slider, includes pickles, slaw, cheese, sauce"},
        {"id": "2", "name": "#2: 2 Sliders", "price": 14.95, "contents": "2 Sliders, includes pickles, slaw, cheese, sauce"},
        {"id": "3", "name": "#3: 2 Tenders", "price": 12.95, "contents": "2 Tenders, includes fries, pickles, toast, sauce"},
        {"id": "4", "name": "#4: 1 Tender + 1 Slider", "price": 13.95, "contents": "1 Tender + 1 Slider, includes pickles, slaw, cheese, sauce"},
        {"id": "5", "name": "#5: 1 Tender Wrap", "price": 9.95, "contents": "1 Tender Wrap, includes fries, pickles, slaw, cheese, sauce"},
        {"id": "6", "name": "#6: Loaded Fries", "price": 13.95, "contents": "Chopped chicken, sauce, cheese, toppings on fries"},
        {"id": "7", "name": "#7: Mac Attack", "price": 11.95, "contents": "Half fries, half mac & cheese, chopped tenders, sauce"},
        {"id": "8", "name": "#8: Loaded Mac", "price": 11.95, "contents": "Creamy mac & cheese, chopped tenders, sauce"}
    ],
    "heat_levels": [
        "No Spice",
        "Mild",
        "Hot",
        "Hot Honey",
        "Extra Hot",
        "Scorchin'"
    ],
    "sides": [
        {"name": "Single Slider", "price": 6.95},
        {"name": "Single Tender", "price": 5.00},
        {"name": "Single Wrap", "price": 6.95},
        {"name": "Large Fries", "price": 4.50},
        {"name": "Cheese Fries", "price": 5.50},
        {"name": "Coleslaw", "price": 4.00},
        {"name": "Mac & Cheese", "price": 5.00},
        {"name": "Extra Drink", "price": 1.50}
    ],
    "milkshakes": [
        {"name": "Vanilla Shake", "price": 7.95},
        {"name": "Nutella Magic Shake", "price": 7.95},
        {"name": "Strawberry Shake", "price": 7.95},
        {"name": "Cookies & Cream Shake", "price": 7.95},
        {"name": "Peanut Butter Shake", "price": 7.95},
        {"name": "Chocolate Shake", "price": 7.95}
    ],
    "smoothies": [
        {"name": "Mango Lassi Smoothie", "price": 6.95},
        {"name": "Tropical Smoothie", "price": 6.95}
    ]
}

def get_full_menu() -> Dict[str, Any]:
    """
    Returns the complete menu items structured by category.
    """
    return MENU_DATABASE

def format_menu_for_voice() -> str:
    """
    Formats the menu into a concise string optimized for TTS (Text-to-Speech) delivery.
    """
    lines = ["Here's our menu:"]
    for combo in MENU_DATABASE["combos"]:
        lines.append(f"Combo {combo['id']}: {combo['name']} for ${combo['price']:.2f}.")
    
    lines.append(f"Spice options range from No Spice up to Scorchin'.")
    lines.append("We also have milkshakes for $7.95 like Nutella Magic, Cookies and Cream, and Strawberry.")
    return " ".join(lines)

def get_item_price(item_name: str) -> Optional[float]:
    """
    Looks up an item in the menu and returns its price.
    """
    query = item_name.lower().strip()
    
    # Check combos
    for combo in MENU_DATABASE["combos"]:
        if query in combo["name"].lower() or f"#{combo['id']}" in query or combo["id"] == query:
            return combo["price"]
            
    # Check sides
    for side in MENU_DATABASE["sides"]:
        if query in side["name"].lower():
            return side["price"]
            
    # Check shakes
    for shake in MENU_DATABASE["milkshakes"]:
        if query in shake["name"].lower():
            return shake["price"]
            
    # Check smoothies
    for smoothie in MENU_DATABASE["smoothies"]:
        if query in smoothie["name"].lower():
            return smoothie["price"]
            
    return None
