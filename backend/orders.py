from cart import view_cart, clear_cart

orders = []


def preview_order():
    cart_data = view_cart()

    if not cart_data["items"]:
        return {"message": "Your cart is empty"}

    return {
        "message": "Order preview",
        "items": cart_data["items"],
        "total_price": cart_data["total_price"]
    }


def place_order(confirmed=False):
    cart_data = view_cart()

    if not cart_data["items"]:
        return {"message": "Your cart is empty"}

    total = cart_data["total_price"]

    if total > 2000 and not confirmed:
        return {
            "message": "Order exceeds ₹2000. Please confirm before placing."
        }

    order = {
        "order_id": len(orders) + 1,
        "items": cart_data["items"].copy(),
        "total_price": total,
        "status": "Placed"
    }

    orders.append(order)
    clear_cart()

    return order


def track_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:
            return order

    return {"message": "Order not found"}


def cancel_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:
            order["status"] = "Cancelled"
            return order

    return {"message": "Order not found"}
def return_order(order_id):
    for order in orders:
        if order["order_id"] == order_id:

            if order["status"] == "Cancelled":
                return {"message": "Cancelled orders cannot be returned"}

            if order["status"] == "Returned":
                return {"message": "Order is already returned"}

            order["status"] = "Returned"

            return {
                "message": "Return request submitted successfully",
                "order": order
            }

    return {"message": "Order not found"}