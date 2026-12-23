import csv
from pathlib import Path

DATA_FILE = Path(__file__).parent / "data" / "restaurants.csv"


def load_restaurants():
    restaurants = []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            restaurants.append({
                "id": row["id"],
                "name": row["name"],
                "location": row["city"],
                "cuisine": row["cuisine"],
                "description": row["description"],
                "lat": float(row["lat"]),
                "lng": float(row["lng"]),
                "rating": float(row["rating"]),
                "open_hours": row["open_hours"],
                "is_open": row["is_open"].lower() == "true",
                "price_band": int(row["price_band"])
            })

    return restaurants


def get_all_restaurants():
    return load_restaurants()


def search_restaurants(location=None, cuisine=None):
    results = load_restaurants()

    if location:
        results = [
            r for r in results
            if location.lower() in r["location"].lower()
        ]

    if cuisine:
        results = [
            r for r in results
            if cuisine.lower() in r["cuisine"].lower()
        ]

    return results