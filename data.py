# Mock products with prices
PRODUCTS = {
    "prod1": {"price": 10.0},
    "prod2": {"price": 20.0},
    "prod3": {"price": 15.0}
}

# Mock warehouses: id, lat/long, inventory {product_id: qty}
WAREHOUSES = [
    {"id": "wh1", "lat": 40.7128, "lon": -74.0060, "inventory": {"prod1": 100, "prod2": 50, "prod3": 0}},  # NYC
    {"id": "wh2", "lat": 34.0522, "lon": -118.2437, "inventory": {"prod1": 200, "prod2": 0, "prod3": 100}},  # LA
    {"id": "wh3", "lat": 51.5074, "lon": -0.1278, "inventory": {"prod1": 150, "prod2": 75, "prod3": 50}}  # London
]
