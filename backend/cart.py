import csv
from pathlib import Path

cart = []

DATA_FILE = Path(__file__).parent / "data" / "dishes.csv"

def get_dish_price(dish_id):
    with open(DATA_FILE, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["id"].strip().upper() == str(dish_id).strip().upper():
                return int(row["price"])
    return None

def add_to_cart(item):
    dish_id = item.get("dish_id") or item.get("DISH_ID")
    price = get_dish_price(dish_id)

    if price is None:
        return {"error": "Dish not found"}

    item["price"] = price
    cart.append(item)

    return {
        "message": "Item added to cart successfully",
        "cart": cart
    }

def view_cart():
    total = sum(
        item["price"] * item.get("quantity", 1)
        for item in cart
    )
    return {
        "items": cart,
        "total_price": total
    }

def clear_cart():
    cart.clear()
    return {"message": "Cart cleared successfully"}