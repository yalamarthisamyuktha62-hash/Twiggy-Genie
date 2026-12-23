from mcp.server.fastmcp import FastMCP
from restaurants import search_restaurants as search_data
from menu import get_menu_by_restaurant
from cart import add_to_cart as add_item, view_cart as get_cart
from orders import preview_order as preview_data
from orders import place_order as place_data
from orders import track_order as track_data
from orders import cancel_order as cancel_data
from orders import return_order as return_data

mcp = FastMCP("Twiggy Genie")


@mcp.tool()
def search_restaurants(location: str = "", cuisine: str = ""):
    return search_data(location or None, cuisine or None)


@mcp.tool()
def get_menu(restaurant_id: str):
    return get_menu_by_restaurant(restaurant_id)


@mcp.tool()
def add_to_cart(item: dict):
    return add_item(item)


@mcp.tool()
def view_cart():
    return get_cart()


@mcp.tool()
def preview_order():
    return preview_data()


@mcp.tool()
def place_order(confirmed: bool = False):
    return place_data(confirmed)


@mcp.tool()
def track_order(order_id: int):
    return track_data(order_id)


@mcp.tool()
def cancel_order(order_id: int):
    return cancel_data(order_id)


@mcp.tool()
def return_order(order_id: int):
    return return_data(order_id)


if __name__ == "__main__":
    mcp.run()