# Bài tập: Sửa lỗi API lọc đơn hàng theo trạng thái

## 1. Phân tích lỗi

### Endpoint hiện tại có Path Parameter không?
Có. Endpoint `/orders/status/{status}` có sử dụng Path Parameter.

### Path Parameter trong bài này là gì?
Path Parameter trong bài này là `status`.

### Khi gọi /orders/status/pending, biến status nhận giá trị gì?
Khi gọi `/orders/status/pending`, biến `status` trong hàm `get_orders_by_status` sẽ nhận giá trị chuỗi là `"pending"`.

### Vì sao API hiện tại trả về sai dữ liệu?
API hiện tại trả về sai dữ liệu vì hàm `get_orders_by_status` chỉ đơn thuần trả về toàn bộ danh sách `orders` mà không hề sử dụng giá trị của biến `status` để lọc dữ liệu.

### Dòng code nào đang khiến API bỏ qua giá trị status?
Dòng code `return orders` là dòng đang khiến API bỏ qua giá trị của Path Parameter `status`.

## 2. Chức năng đã làm

Bài tập này yêu cầu sửa lỗi API lọc đơn hàng theo trạng thái. Các chức năng đã được triển khai bao gồm:

*   API `GET /orders/status/{status}` đã được sửa đổi để nhận trạng thái đơn hàng từ URL.
*   Chỉ trả về các đơn hàng có trạng thái trùng khớp với giá trị `status` được truyền.
*   Kiểm tra tính hợp lệ của trạng thái đơn hàng: chỉ chấp nhận `pending`, `paid`, `cancelled`.
*   Nếu trạng thái không hợp lệ, API sẽ trả về phản hồi lỗi với mã trạng thái 400 và thông báo `{"message": "Trạng thái đơn hàng không hợp lệ"}`.

## 3. Hướng dẫn chạy chương trình

Để chạy ứng dụng FastAPI này, bạn cần thực hiện các bước sau:

1.  **Cài đặt các thư viện cần thiết:**
    ```bash
    pip install fastapi uvicorn
    ```

2.  **Lưu mã nguồn:**
    Lưu nội dung của file `main.py` được cung cấp bên dưới vào một file có tên `main.py` trong thư mục làm việc của bạn.

3.  **Chạy ứng dụng FastAPI:**
    Mở terminal hoặc command prompt, điều hướng đến thư mục chứa file `main.py` và chạy lệnh sau:
    ```bash
    uvicorn main:app --reload
    ```
    Ứng dụng sẽ chạy trên `http://127.0.0.1:8000`.

4.  **Kiểm tra API:**
    Bạn có thể sử dụng trình duyệt hoặc công cụ như Postman/Insomnia/curl để gửi các yêu cầu GET tới các endpoint sau:

    *   **Lấy đơn hàng đang chờ xử lý:**
        `http://127.0.0.1:8000/orders/status/pending`

    *   **Lấy đơn hàng đã thanh toán:**
        `http://127.0.0.1:8000/orders/status/paid`

    *   **Lấy đơn hàng đã hủy:**
        `http://127.0.0.1:8000/orders/status/cancelled`

    *   **Kiểm tra trạng thái không hợp lệ:**
        `http://127.0.0.1:8000/orders/status/shipping` (sẽ trả về lỗi)