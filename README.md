

https://github.com/user-attachments/assets/8640f170-7ffd-4a0a-bc3b-256915b703bb

# FastAPI Hugging Face Model Web API 

## 1. Thông tin sinh viên
- **Họ và tên:** *Trương Đoàn Công Thành*
- **Mã số sinh viên (MSSV):** 24120451
- **Lớp:** 24CTT3

## 2. Thông tin Mô hình
Bài tập này triển khai mô hình học ngôn ngữ:
- **Tên mô hình:** `google/flan-t5-base`
- **Hugging Face Link:** https://huggingface.co/google/flan-t5-base

## 3. Mô tả ngắn
- Đây là một hệ thống Web API RESTful được xây dựng bằng framework FastAPI của Python nhằm đóng gói lại mô hình `google/flan-t5-base`. 
- Sử dụng thư viện `transformers` của Hugging Face, hệ thống khởi tạo Tokenizer và Generator Text-to-Text (`T5ForConditionalGeneration`) để thực hiện các suy luận ngôn ngữ tự nhiên thông qua các endpoints HTTP như dịch văn bản. 
- Sử dụng chức năng dịch qua tiếng Pháp vì Tiếng Việt không được hỗ trợ chính xác trong mô hình này.Mặc dù nó có khả năng "Zero-shot" (đoán và sinh ra) Tiếng Việt nhưng độ mượt mà, văn phong hoặc một số từ vựng phức tạp sẽ không thể hoàn hảo và chính xác xuất sắc như tiếng Pháp được (đôi lúc nó có thể dịch sai hoặc giữ nguyên tiếng Anh).
  + Ví dụ: "translate English to Vietnamese: My wallet is like an onion. When I open it, I cry." -> "Các ca tm thy nhng tm." (Đã được làm và chạy thử)
- Mã nguồn trong dự án tuân thủ tiêu chuẩn bình luận `Doxygen` để tăng tính minh bạch và có sử dụng thư viện `Pydantic` để tự động xác thực lỗi dữ liệu đầu vào.

## 4. Hướng dẫn cài đặt và chạy chương trình

### 4.1. Khởi tạo môi trường ảo và cài đặt thư viện
Để tránh xung đột hệ thống và giảm tải thư viện cho máy tính gốc, dự án nên được chạy hoàn toàn trong vùng môi trường ảo (virtual environment).
Tại thư mục chứa dự án, mở Terminal (hoặc PowerShell) và lần lượt tiến hành:

1. **Tạo môi trường ảo `venv`:**
   ```bash
   python -m venv venv
   ```
2. **Kích hoạt môi trường `venv`:**
   - Trên **Windows**:
     ```bash
     .\venv\Scripts\activate
     ```
   - Trên **macOS / Linux**:
     ```bash
     source venv/bin/activate
     ```
3. **Cài đặt các gói phụ thuộc:**
   Sau khi kích hoạt (hiện chữ `(venv)` ở đầu dòng lệnh), hãy cài đặt thư viện:
   ```bash
   pip install -r requirements.txt
   ```

### 4.2. Chạy ứng dụng FastAPI Server
Sau khi cài đặt xong thư viện, khởi động máy chủ Web qua lệnh `uvicorn`:
```bash
uvicorn main:app --reload
```
- Máy chủ sẽ chạy mặc định tại địa chỉ: `http://127.0.0.1:8000`
- Giao diện tài liệu (Swagger UI) tự động: `http://127.0.0.1:8000/docs`
*(Lưu ý: Trong lần khởi chạy đầu tiên, mã nguồn máy chủ có thể mất vài giây để khởi tạo bộ nhớ cho Model NLP từ Hugging Face vào RAM hoặc tải xuống).*

### 4.3. Chạy script kiểm thử (Test Suite)
Để tự động gửi tất cả các test-case đánh giá API của hệ thống (bao gồm các test case thông minh bắt báo lỗi 422), hãy mở một cửa sổ terminal mới và chạy lệnh cắm nối:
```bash
python test_api.py
```

## 5. Hướng dẫn gọi API (Request & Response)

### 5.1. Giới thiệu (GET `/`)
- **Mô tả:** Trả về thông tin giới thiệu chung của kiến trúc Web API.
- **Request:**
  ```http
  GET http://127.0.0.1:8000/
  ```

### 5.2. Kiểm tra trạng thái (GET `/health`)
- **Mô tả:** Đảm bảo hệ thống cùng với mô hình máy học đã sẵn sàng.
- **Request:**
  ```http
  GET http://127.0.0.1:8000/health
  ```

### 5.3. Suy luận mô hình (POST `/predict`)
- **Mô tả:** Gắn API kết nối tới Model nội bộ xử lý văn bản yêu cầu và dự đoán.
- **Request:**
  ```http
  POST http://127.0.0.1:8000/predict
  Content-Type: application/json
  ```
  **Body (JSON):**
  ```json
  {
    "text": "translate English to French: If you think you are too small to make a difference, try sleeping with a mosquito.",
    "max_length": 150
  }
  ```
- **Response (200 OK - Thành công):**
  ```json
  {
    "input": "translate English to French: If you think you are too small to make a difference, try sleeping with a mosquito.",
    "output": "Si vous pensez que vous êtes trop petit pour faire une différence, prenez la sainte avec un mosquito."
  }
  ```
- **Response (422 Unprocessable Entity - Lỗi trong trường hợp format cấu trúc tồi):**
  ```json
  {
    "detail": [
        {
            "type": "string_too_short",
            "loc": [
                "body",
                "text"
            ],
            "msg": "String should have at least 1 character",
            "input": "",
            "ctx": {
                "min_length": 1
            }
        }
    ]
  }
  ```

## 6. Video Demo

https://github.com/user-attachments/assets/185c67f4-0462-44c4-a870-a15eeccf15c2




