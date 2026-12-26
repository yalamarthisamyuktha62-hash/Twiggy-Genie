import streamlit as st
import requests

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Twiggy Genie",
    page_icon="🍔",
    layout="wide"
)

API_URL = "https://twiggy-genie-1-umzp.onrender.com"

CITIES = [
    "Bengaluru",
    "Hyderabad",
    "Chennai",
    "Delhi",
    "Mumbai",
    "Pune"
]

CATEGORIES = [
    "Biryani",
    "Chinese",
    "Desserts",
    "Healthy ",
    "North Indian",
    "Seafood",
    "South Indian",
    "Street Food",
    
]

# ---------------- SESSION STATE ----------------

if "restaurants" not in st.session_state:
    st.session_state.restaurants = []

if "menu" not in st.session_state:
    st.session_state.menu = []

if "selected_restaurant" not in st.session_state:
    st.session_state.selected_restaurant = None

if "last_order_id" not in st.session_state:
    st.session_state.last_order_id = None


# ---------------- API FUNCTIONS ----------------

def api_get(endpoint):
    try:
        response = requests.get(
            API_URL + endpoint,
            timeout=60
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"Backend Error: {error}")
        return None


def api_post(endpoint, data=None, params=None):
    try:
        response = requests.post(
            API_URL + endpoint,
            json=data,
            params=params,
            timeout=60
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"Backend Error: {error}")
        return None


def api_delete(endpoint):
    try:
        response = requests.delete(
            API_URL + endpoint,
            timeout=60
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        st.error(f"Backend Error: {error}")
        return None


def get_list(data):
    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ["restaurants", "items", "data", "results"]:
            if isinstance(data.get(key), list):
                return data[key]

    return []


def get_value(item, *keys):
    for key in keys:
        value = item.get(key)
        if value is not None:
            return str(value).strip()
    return ""


# ---------------- SIDEBAR ----------------

st.sidebar.title("🍔 Twiggy Genie")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Restaurants",
        "Food Menu",
        "My Cart",
        "Place Order",
        "Track Order",
        "API Status"
    ]
)


# ---------------- HOME ----------------

if page == "Home":

    st.title("🍔 Welcome to Twiggy Genie")

    st.subheader("AI-Powered Food Ordering Assistant")

    st.write(
        "Discover restaurants, explore delicious food "
        "and order your favourite dishes!"
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    col1.metric("Cities", "6")
    col2.metric("Food Categories", "9")
    col3.metric("Platform", "Online")

    st.info("Select Restaurants from the sidebar to get started.")


# ---------------- RESTAURANTS ----------------

elif page == "Restaurants":

    st.title("🏙️ Find Restaurants")

    col1, col2 = st.columns(2)

    with col1:
        selected_city = st.selectbox(
            "🏙️ Select City",
            CITIES
        )

    with col2:
        selected_category = st.selectbox(
            "🍽️ Select Food Category",
            ["All Categories"] + CATEGORIES
        )

    if st.button("🔍 Search Restaurants", use_container_width=True):

        data = api_get("/restaurants")

        if data is not None:
            st.session_state.restaurants = get_list(data)

    restaurants = st.session_state.restaurants

    if restaurants:

        filtered_restaurants = []

        for restaurant in restaurants:

            city = get_value(
                restaurant,
                "location",
                "LOCATION",
                "city",
                "CITY"
            )

            cuisine = get_value(
                restaurant,
                "cuisine",
                "CUISINE",
                "category",
                "CATEGORY"
            )

            city_match = (
                city.lower() == selected_city.lower()
            )

            category_match = (
                selected_category == "All Categories"
                or selected_category.lower() in cuisine.lower()
            )

            if city_match and category_match:
                filtered_restaurants.append(restaurant)

        st.success(
            f"{len(filtered_restaurants)} restaurants found"
        )

        if filtered_restaurants:

            for start in range(0, len(filtered_restaurants), 2):

                columns = st.columns(2)

                for index, restaurant in enumerate(
                    filtered_restaurants[start:start + 2]
                ):

                    with columns[index]:

                        name = get_value(
                            restaurant,
                            "name",
                            "NAME"
                        )

                        restaurant_id = get_value(
                            restaurant,
                            "id",
                            "restaurant_id",
                            "RESTAURANT_ID"
                        )

                        cuisine = get_value(
                            restaurant,
                            "cuisine",
                            "CUISINE"
                        )

                        rating = get_value(
                            restaurant,
                            "rating",
                            "RATING"
                        )

                        description = get_value(
                            restaurant,
                            "description",
                            "DESCRIPTION"
                        )

                        st.markdown("---")
                        st.subheader("🍴 " + name)

                        st.write("📍", city)
                        st.write("🍽️", cuisine)
                        st.write("⭐ Rating:", rating)

                        if description:
                            st.write(description)

                        if st.button(
                            "View Menu",
                            key=f"restaurant_{restaurant_id}"
                        ):

                            st.session_state.selected_restaurant = restaurant
                            st.session_state.menu = []

                            st.success(
                                f"{name} selected. "
                                "Go to Food Menu."
                            )

        else:
            st.warning(
                "No matching restaurants found in the dataset."
            )

    else:
        st.info("Click Search Restaurants to load restaurants.")


# ---------------- FOOD MENU ----------------

elif page == "Food Menu":

    st.title("🍕 Food Menu")

    data = api_get("/restaurants")

    if data is not None:

        restaurants = get_list(data)

        if restaurants:

            restaurant_options = {}

            for restaurant in restaurants:

                name = get_value(
                    restaurant,
                    "name",
                    "NAME"
                )

                restaurant_id = get_value(
                    restaurant,
                    "id",
                    "restaurant_id",
                    "RESTAURANT_ID"
                )

                if name and restaurant_id:
                    restaurant_options[name] = restaurant_id

            if restaurant_options:

                names = list(restaurant_options.keys())

                selected_name = st.selectbox(
                    "Choose Restaurant",
                    names
                )

                restaurant_id = restaurant_options[selected_name]

                if st.button("Show Food Menu"):

                    menu_data = api_get(
                        f"/restaurants/{restaurant_id}/menu"
                    )

                    if menu_data is not None:
                        st.session_state.menu = get_list(menu_data)

                menu = st.session_state.menu

                if menu:

                    food_options = {}

                    for food in menu:

                        food_name = get_value(
                            food,
                            "name",
                            "dish_name",
                            "NAME",
                            "DISH_NAME"
                        )

                        if food_name:
                            food_options[food_name] = food

                    if food_options:

                        selected_food_name = st.selectbox(
                            "Select Food",
                            list(food_options.keys())
                        )

                        food = food_options[selected_food_name]

                        st.subheader("🍽️ " + selected_food_name)

                        price = get_value(food, "price", "PRICE")

                        st.write(f"💰 Price: ₹{price}")

                        quantity = st.number_input(
                            "Quantity",
                            min_value=1,
                            max_value=20,
                            value=1
                        )

                        if st.button("🛒 Add to Cart"):

                            dish_id = get_value(
                                food,
                                "id",
                                "dish_id",
                                "ID",
                                "DISH_ID"
                            )

                            result = api_post(
                                "/cart/add",
                                data={
                                    "dish_id": dish_id,
                                    "quantity": quantity
                                }
                            )

                            if result:
                                if result.get("error"):
                                    st.error(result["error"])
                                else:
                                    st.success("Food added to cart!")
                                    st.json(result)

                else:
                    st.info("Click Show Food Menu to load dishes.")

        else:
            st.warning("No restaurants available.")

    else:
        st.error("Unable to load restaurants.")


# ---------------- MY CART ----------------

elif page == "My Cart":

    st.title("🛒 My Shopping Cart")

    cart_data = api_get("/cart")

    if cart_data is not None:

        items = cart_data.get("items", [])

        if items:

            for item in items:

                st.write(
                    f"🍽️ {item.get('dish_id')} | "
                    f"Quantity: {item.get('quantity', 1)} | "
                    f"Price: ₹{item.get('price', 0)}"
                )

            st.markdown("---")

            st.subheader(
                f"Total Price: ₹{cart_data.get('total_price', 0)}"
            )

            if st.button("🗑️ Clear Cart"):

                result = api_delete("/cart/clear")

                if result:
                    st.success("Cart cleared successfully!")
                    st.rerun()

        else:
            st.info("Your cart is empty.")


# ---------------- PLACE ORDER ----------------

elif page == "Place Order":

    st.title("✅ Place Your Order")

    preview = api_get("/orders/preview")

    if preview is not None:

        if preview.get("items"):

            st.subheader("Order Preview")

            st.json(preview)

            confirmed = st.checkbox(
                "I confirm my order."
            )

            if st.button("✅ Place Order"):

                if confirmed:

                    result = api_post(
                        "/orders/place",
                        params={"confirmed": True}
                    )

                    if result:

                        if result.get("order_id"):

                            order_id = result["order_id"]

                            st.session_state.last_order_id = order_id

                            st.success("Order placed successfully!")

                            st.subheader(
                                f"Your Order ID: {order_id}"
                            )

                            st.json(result)

                        else:
                            st.warning(
                                result.get(
                                    "message",
                                    "Order could not be placed."
                                )
                            )

                else:
                    st.warning("Please confirm your order first.")

        else:
            st.info("Your cart is empty.")


# ---------------- TRACK ORDER ----------------

elif page == "Track Order":

    st.title("📦 Track Your Order")

    default_id = st.session_state.last_order_id or 1

    order_id = st.number_input(
        "Enter Order ID",
        min_value=1,
        step=1,
        value=int(default_id)
    )

    if st.button("🔍 Track Order"):

        result = api_get(
            f"/orders/{int(order_id)}"
        )

        if result:

            if result.get("message") == "Order not found":
                st.error("Order not found. Check your Order ID.")
            else:
                st.success("Order details found!")
                st.json(result)

    st.markdown("---")

    st.subheader("Manage Order")

    if st.button("❌ Cancel Order"):

        result = api_post(
            f"/orders/{int(order_id)}/cancel"
        )

        if result:
            st.json(result)

    if st.button("↩️ Return Order"):

        result = api_post(
            f"/orders/{int(order_id)}/return"
        )

        if result:
            st.json(result)


# ---------------- API STATUS ----------------

elif page == "API Status":

    st.title("🔌 Backend API Status")

    if st.button("Check Connection"):

        result = api_get("/health")

        if result:
            st.success("Backend Connected Successfully")
