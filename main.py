from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI()

# Dữ liệu mẫu về đơn hàng
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

# Danh sách các trạng thái hợp lệ
VALID_STATUSES = ["pending", "paid", "cancelled"]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    """
    Lọc danh sách đơn hàng theo trạng thái được truyền qua URL.
    Nếu trạng thái không hợp lệ, trả về thông báo lỗi.
    """
    # 1. Kiểm tra trạng thái có hợp lệ không
    if status not in VALID_STATUSES:
        return JSONResponse(status_code=400, content={"message": "Trạng thái đơn hàng không hợp lệ"})
    
    # 2. Lọc đơn hàng dựa trên trạng thái hợp lệ
    # Dòng code này đã được sửa để lọc dữ liệu
    filtered_orders = [order for order in orders if order["status"] == status]
    
    # 3. Trả về danh sách đơn hàng đã lọc
    return filtered_orders