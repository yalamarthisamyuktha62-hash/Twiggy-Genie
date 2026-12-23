import csv 
from pathlib import Path
DATA_FILE = Path(__file__).resolve().parent.joinpath("data", "dishes.csv")
def load_menus():
    menus = []

    try:
        with DATA_FILE.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                menus.append({
                    "id": row["id"],
                    "restaurant_id": row["restaurant_id"],
                    "name": row["name"],
                    "veg_type": row["veg_type"],
                    "jain_friendly": row["jain_friendly"].strip().lower() == "true",
                    "spice_level": int(row["spice_level"]),
                    "allergens": row["allergens"].split(";") if row["allergens"] else [],
                    "price": int(row["price"]),
                    "prep_minutes": int(row["prep_minutes"]),
                    "rating": float(row["rating"])
                })

    except FileNotFoundError:
        print(f"Dataset file not found: {DATA_FILE}")
        return []

    return menus


def get_menu_by_restaurant(restaurant_id):
    menus = load_menus()
    filtered_menus = []

    for item in menus:
        if item["restaurant_id"].strip().upper() == restaurant_id.strip().upper():
            filtered_menus.append(item)

    return filtered_menus