# Twiggy Genie – AI Food Ordering Agent

## 1. Project Overview

Twiggy Genie is an AI-powered food ordering agent that helps users discover restaurants, explore menus, manage carts, place orders, and track orders.
<img width="1536" height="1024" alt="WhatsApp Image 2026-12-24 at 9 42 56 PM" src="https://github.com/user-attachments/assets/746c88d0-6a8a-41e9-b8a7-d30bbe513c22" />

## 2. System Architecture

The project follows a modular backend architecture.

### Architecture Components
- User: Sends food-ordering requests.
- FastAPI Backend: Handles API requests and responses.
- Restaurant Module: Searches and displays restaurant information.
- Menu Module: Retrieves restaurant menus and dish details.
- Cart Module: Manages cart items and calculates totals.
- Order Module: Handles order preview, placement, tracking, cancellation, and returns.
- Authentication Module: Supports registration, login, and profile retrieval.
- MCP Server: Exposes food-ordering operations as AI-agent tools.
- CSV/JSON Files: Store sample restaurant and dish data.

## 3. Technology Stack
- Python
- FastAPI
- MCP (Model Context Protocol)
- FastMCP
- CSV and JSON
- Git
- GitHub

## 4. Main Modules

### Restaurant Module
Searches restaurants and provides restaurant details.

### Menu Module
Displays available dishes for a selected restaurant.

### Cart Module
Adds items, manages quantities, and calculates the total price.

### Order Module
Supports order preview, order placement, tracking, cancellation, and return requests.

### Authentication Module
Provides user registration, login, and profile functionality.

### MCP Integration
The MCP server provides nine tools:

1. search_restaurants
2. get_menu
3. add_to_cart
4. view_cart                                                     
5. preview_order
6. place_order
7. track_order
8. cancel_order
9. return_order

## 5. API Layer

The FastAPI backend provides endpoints for:
- Restaurant discovery
- Menu retrieval
- Cart management
- Order management
- User authentication
- User profile retrieval

## 6. Data Flow

1. The user sends a request.
2. FastAPI receives the request.
3. The relevant backend module processes it.
4. The module reads or updates the project data.
5. FastAPI returns a response.
6. MCP tools expose supported operations to an AI agent.
   <img width="1536" height="1024" alt="WhatsApp Image 2026-12-24 at 9 47 28 PM" src="https://github.com/user-attachments/assets/c6d5a9d8-7953-4c36-bf26-b53dd3767627" />



## 7. Frontend Development

### Technologies Used
- Python
- Streamlit
- Requests

### Description
The frontend of Twiggy Genie is developed using Streamlit.
It provides a simple and interactive user interface for customers.

### Key Features
- Home Page
- Restaurants
- Food Menu
- My Cart
- Place Order
- Track Order
- API Status

### Backend Integration
The frontend communicates with the FastAPI backend through HTTP requests.
https://twiggy-genie-1-umzp.onrender.com/docs

### Deployment
The frontend is deployed using Streamlit Community Cloud.

### Live Application
https://yalamarthisamyuktha62-hash-twiggy-genie-frontendapp-rug7ud.streamlit.app/

## 8. Current Limitations

- Uses sample project data.
- Cart and order data are not backed by a production database.
- Live restaurant availability and delivery integration are not confirmed.
- Online payment integration is not implemented.
- Public deployment is not yet confirmed.

## 9. Future Enhancements

- Database integration
- Improved authentication and security
- Online payment gateway
- Real-time restaurant and delivery integration
- User-friendly frontend
- AI-based food recommendations
- Cloud deployment
  <img width="1536" height="1024" alt="WhatsApp Image 2026-12-24 at 9 47 23 PM" src="https://github.com/user-attachments/assets/fe75f00e-881c-4592-9606-3aa4c3be3fb4" />


## 10. Conclusion

Twiggy Genie demonstrates how FastAPI and MCP can be used to build a modular AI-powered food-ordering system. The project provides a foundation for future intelligent food-ordering applications.
