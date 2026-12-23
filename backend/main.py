from fastapi import FastAPI

from auth import register_user, login_user, get_profile

from restaurants import get_all_restaurants, search_restaurants
from menu import get_menu_by_restaurant
from cart import add_to_cart, view_cart, clear_cart
from orders import (
    return_order,
    preview_order,
    place_order,
    track_order,
    cancel_order
)

app = FastAPI(
    title="Twiggy Genie",
    description="AI-Powered Food Ordering Agent",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Twiggy Genie!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/restaurants")
def get_restaurants():
    return get_all_restaurants()


@app.get("/restaurants/search")
def search_restaurant_api(location: str = None, cuisine: str = None):
    return search_restaurants(location, cuisine)


@app.get("/restaurants/{restaurant_id}/menu")
def get_restaurant_menu(restaurant_id: str):
    return get_menu_by_restaurant(restaurant_id)


@app.post("/cart/add")
def add_cart_item(item: dict):
    return add_to_cart(item)


@app.get("/cart")
def get_cart():
    return view_cart()


@app.delete("/cart/clear")
def delete_cart():
    return clear_cart()


@app.get("/orders/preview")
def preview_order_api():
    return preview_order()


@app.post("/orders/place")
def place_order_api(confirmed: bool = False):
    return place_order(confirmed)


@app.get("/orders/{order_id}")
def track_order_api(order_id: int):
    return track_order(order_id)


@app.post("/orders/{order_id}/return")
def return_order_api(order_id: int):
    return return_order(order_id)


@app.post("/orders/{order_id}/cancel")
def cancel_order_api(order_id: int):
    return cancel_order(order_id)

@app.post("/register")
def register_api(user: dict):
    return register_user(
        user["name"],
        user["email"],
        user["password"]
    )


@app.post("/login")
def login_api(user: dict):
    return login_user(
        user["email"],
        user["password"]
    )


@app.get("/profile/{user_id}")
def profile_api(user_id: int):
    return get_profile(user_id)