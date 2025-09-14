# Restaurant Menu Data
RESTAURANT_MENU = {
    "indian": {
        "name": "Indian Cuisine",
        "soups": {
            "tomato_soup": {"name": "Tomato Soup", "price": 120},
            "dal_soup": {"name": "Dal Soup", "price": 100},
            "mulligatawny": {"name": "Mulligatawny Soup", "price": 150},
            "corn_soup": {"name": "Sweet Corn Soup", "price": 110}
        },
        "starters": {
            "samosa": {"name": "Vegetable Samosa (2 pieces)", "price": 80},
            "pakora": {"name": "Mixed Vegetable Pakora", "price": 90},
            "tandoori_chicken": {"name": "Tandoori Chicken (4 pieces)", "price": 180},
            "paneer_tikka": {"name": "Paneer Tikka", "price": 160}
        },
        "main_course": {
            "butter_chicken": {"name": "Butter Chicken with Rice", "price": 280},
            "dal_makhani": {"name": "Dal Makhani with Naan", "price": 220},
            "biryani": {"name": "Chicken Biryani", "price": 250},
            "palak_paneer": {"name": "Palak Paneer with Roti", "price": 200}
        },
        "desserts": {
            "gulab_jamun": {"name": "Gulab Jamun (2 pieces)", "price": 60},
            "kheer": {"name": "Rice Kheer", "price": 70},
            "rasgulla": {"name": "Rasgulla (2 pieces)", "price": 50},
            "kulfi": {"name": "Mango Kulfi", "price": 80}
        }
    },
    "chinese": {
        "name": "Chinese Cuisine",
        "soups": {
            "hot_sour": {"name": "Hot & Sour Soup", "price": 130},
            "sweet_corn": {"name": "Sweet Corn Chicken Soup", "price": 140},
            "wonton": {"name": "Wonton Soup", "price": 150},
            "manchow": {"name": "Manchow Soup", "price": 120}
        },
        "starters": {
            "spring_rolls": {"name": "Vegetable Spring Rolls (4 pieces)", "price": 100},
            "chicken_lollipop": {"name": "Chicken Lollipop (6 pieces)", "price": 180},
            "prawn_crackers": {"name": "Prawn Crackers", "price": 90},
            "chicken_manchurian": {"name": "Chicken Manchurian", "price": 160}
        },
        "main_course": {
            "fried_rice": {"name": "Chicken Fried Rice", "price": 200},
            "noodles": {"name": "Hakka Noodles", "price": 180},
            "szechuan_chicken": {"name": "Szechuan Chicken with Rice", "price": 250},
            "sweet_sour_pork": {"name": "Sweet & Sour Pork", "price": 220}
        },
        "desserts": {
            "ice_cream": {"name": "Vanilla Ice Cream", "price": 60},
            "fortune_cookie": {"name": "Fortune Cookie", "price": 20},
            "mango_pudding": {"name": "Mango Pudding", "price": 80},
            "lychee": {"name": "Lychee in Syrup", "price": 70}
        }
    },
    "italian": {
        "name": "Italian Cuisine",
        "soups": {
            "minestrone": {"name": "Minestrone Soup", "price": 140},
            "tomato_basil": {"name": "Tomato Basil Soup", "price": 130},
            "mushroom": {"name": "Cream of Mushroom Soup", "price": 150},
            "pasta_fagioli": {"name": "Pasta e Fagioli", "price": 120}
        },
        "starters": {
            "bruschetta": {"name": "Bruschetta (4 pieces)", "price": 120},
            "garlic_bread": {"name": "Garlic Bread", "price": 80},
            "mozzarella_sticks": {"name": "Mozzarella Sticks (6 pieces)", "price": 140},
            "antipasto": {"name": "Antipasto Platter", "price": 200}
        },
        "main_course": {
            "spaghetti_carbonara": {"name": "Spaghetti Carbonara", "price": 280},
            "margherita_pizza": {"name": "Margherita Pizza (12 inch)", "price": 300},
            "chicken_parmesan": {"name": "Chicken Parmesan with Pasta", "price": 320},
            "risotto": {"name": "Mushroom Risotto", "price": 250}
        },
        "desserts": {
            "tiramisu": {"name": "Tiramisu", "price": 120},
            "panna_cotta": {"name": "Panna Cotta", "price": 100},
            "gelato": {"name": "Gelato (2 scoops)", "price": 80},
            "cannoli": {"name": "Cannoli (2 pieces)", "price": 90}
        }
    }
}

def get_menu_categories():
    """Get list of available cuisine categories"""
    return list(RESTAURANT_MENU.keys())

def get_cuisine_name(cuisine_key):
    """Get display name for cuisine"""
    return RESTAURANT_MENU[cuisine_key]["name"]

def get_menu_items(cuisine, category):
    """Get menu items for a specific cuisine and category"""
    if cuisine in RESTAURANT_MENU and category in RESTAURANT_MENU[cuisine]:
        return RESTAURANT_MENU[cuisine][category]
    return {}

def get_item_price(cuisine, category, item_key):
    """Get price for a specific menu item"""
    if cuisine in RESTAURANT_MENU and category in RESTAURANT_MENU[cuisine]:
        if item_key in RESTAURANT_MENU[cuisine][category]:
            return RESTAURANT_MENU[cuisine][category][item_key]["price"]
    return 0

def format_menu_for_display(cuisine, category):
    """Format menu items for display"""
    items = get_menu_items(cuisine, category)
    if not items:
        return "No items available in this category."
    
    formatted = []
    for key, item in items.items():
        formatted.append(f"{item['name']} - ₹{item['price']}")
    
    return "\n".join(formatted)

def calculate_order_total(order):
    """Calculate total price for an order"""
    total = 0
    for cuisine, categories in order.items():
        for category, items in categories.items():
            for item_key, quantity in items.items():
                price = get_item_price(cuisine, category, item_key)
                total += price * quantity
    return total

def format_order_summary(order):
    """Format order summary for display"""
    summary = []
    total = 0
    
    for cuisine, categories in order.items():
        cuisine_name = get_cuisine_name(cuisine)
        summary.append(f"\n{cuisine_name}:")
        
        for category, items in categories.items():
            if items:  # Only show categories with items
                summary.append(f"  {category.title()}:")
                for item_key, quantity in items.items():
                    price = get_item_price(cuisine, category, item_key)
                    item_name = RESTAURANT_MENU[cuisine][category][item_key]["name"]
                    item_total = price * quantity
                    total += item_total
                    summary.append(f"    {item_name} x{quantity} = ₹{item_total}")
    
    summary.append(f"\nTotal Amount: ₹{total}")
    return "\n".join(summary)
