from pydantic import BaseModel
from typing import List, Dict

class Item(BaseModel):
    product_id: str
    quantity: int

class Customer(BaseModel):
    name: str

class OrderCreate(BaseModel):
    customer: Customer
    shipping_address: str
    items: List[Item]
    credit_card_number: str

class OrderResponse(BaseModel):
    order_id: str
    customer: Dict
    shipping_address: str
    items: List[Dict]
    warehouse_id: str
    total_amount: float
    status: str
