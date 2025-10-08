from fastapi import FastAPI, HTTPException
from models import OrderCreate, OrderResponse
from utils import select_warehouse, calculate_amount, mock_payment, mock_geocode
from typing import Dict
import uuid
import logging

app = FastAPI(title="Canals Order API")
logger = logging.getLogger(__name__)

@app.post("/orders", response_model=OrderResponse)
def create_order(order_data: OrderCreate):
    try:
        items_dicts = [item.dict() for item in order_data.items]
        
        warehouse_id = select_warehouse(items_dicts, order_data.shipping_address)
        total_amount = calculate_amount(items_dicts)
        order_id_placeholder = str(uuid.uuid4())
        desc = f"Order {order_id_placeholder}"
        if not mock_payment(order_data.credit_card_number, total_amount, desc):
            raise HTTPException(status_code=402, detail="Payment failed")
        
        order_id = str(uuid.uuid4())
        logger.info(f"Order {order_id} created from {warehouse_id}")
        return OrderResponse(
            order_id=order_id,
            customer=order_data.customer.dict(),
            shipping_address=order_data.shipping_address,
            items=[item.dict() for item in order_data.items],
            warehouse_id=warehouse_id,
            total_amount=total_amount,
            status="created"
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        raise HTTPException(status_code=500, detail="Internal error")

