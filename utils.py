import math
import logging
from typing import Optional, Tuple, List, Dict
from data import WAREHOUSES, PRODUCTS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def mock_geocode(address: str) -> Tuple[float, float]:
    """Mock address to lat/long. Extend with real API like Geoapify."""
    mock_coords = {
        "NYC": (40.7128, -74.0060),
        "LA": (34.0522, -118.2437),
        "London": (51.5074, -0.1278)
    }
    # Simple keyword match; in prod, use fuzzy or real service
    for city, coords in mock_coords.items():
        if city.lower() in address.lower():
            return coords
    raise ValueError("Invalid address")  # Or default

def haversine(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate distance in km using Haversine formula."""
    R = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (math.sin(dlat / 2)**2 + math.cos(math.radians(lat1)) *
         math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2)
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c

def select_warehouse(items: List[Dict]) -> Optional[str]:
    """Find warehouse with stock; pick closest to shipping coords."""
    ship_lat, ship_lon = mock_geocode(shipping_address)  # Assume passed or global; better as param
    candidates = []
    for wh in WAREHOUSES:
        sufficient = True
        for item in items:
            prod_id = item["product_id"]
            qty = item["quantity"]
            if prod_id not in wh["inventory"] or wh["inventory"][prod_id] < qty:
                sufficient = False
                break
        if sufficient:
            dist = haversine(ship_lat, ship_lon, wh["lat"], wh["lon"])
            candidates.append((wh["id"], dist))
    if not candidates:
        raise ValueError("No warehouse with sufficient inventory")
    return min(candidates, key=lambda x: x[1])[0]  # Min dist ID

def calculate_amount(items: List[Dict]) -> float:
    """Sum quantity * price."""
    total = 0.0
    for item in items:
        prod_id = item["product_id"]
        qty = item["quantity"]
        if prod_id not in PRODUCTS:
            raise ValueError(f"Unknown product: {prod_id}")
        total += qty * PRODUCTS[prod_id]["price"]
    return total

def mock_payment(card: str, amount: float, description: str) -> bool:
    """Simulate external payment API call."""
    # Mock: Always succeed if card len > 10; else fail
    if len(card.replace(" ", "")) < 13:
        logger.warning("Payment failed: Invalid card")
        return False
    logger.info(f"Payment processed: {amount} for {description}")
    return True
