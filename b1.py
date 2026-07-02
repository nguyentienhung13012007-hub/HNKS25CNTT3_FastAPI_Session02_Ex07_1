# # order_id = 999	
# # HTTP 200 OK


# # {"message": "Order not found"}

# # HTTP 404 Not Found


# # {"detail": "Order not found"}

# # Lỗi mã trạng thái "ảo": Không tìm thấy tài nguyên nhưng vẫn trả về mã thành công (200 OK) thay vì mã lỗi chuẩn RESTful (404 Not Found).

# order_id = 1	
# HTTP 200 OK


# { "id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0, "profit_margin": 0.25, "supplier_id": SUP_DELL_01" }

# HTTP 200 OK


# { "id": 1, "customer_name": "Nguyen Van A", "total_amount": 1500000.0 }

# Lộ thông tin nhạy cảm: Trả về toàn bộ dữ liệu nội bộ bao gồm biên lợi nhuận (profit_margin) và ID nhà cung ứng (supplier_id).
# code

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {
        "id": 1,
        "customer_name": "Nguyen Van A",
        "total_amount": 1500000.0,
        "profit_margin": 0.25,      
        "supplier_id": "SUP_DELL_01"
    },
    {
        "id": 2,
        "customer_name": "Tran Thi B",
        "total_amount": 350000.0,
        "profit_margin": 0.30,       
        "supplier_id": "SUP_LOGI_02"  
    }
]

class OrderInternal(BaseModel):
    id: int
    customer_name: str
    total_amount: float
    profit_margin: float
    supplier_id: str

class OrderResponse(BaseModel):
    id: int
    customer_name: str
    total_amount: float

@app.get("/orders/{order_id}", response_model=OrderResponse)
def get_order_detail(order_id: int):
    for order in orders_db:
        if order["id"] == order_id:
            return order 
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND, 
        detail="Order not found"
    )