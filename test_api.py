"""
@file test_api.py
@brief Kịch bản giả lập client dùng để kiểm thử ứng dụng Web API cục bộ một cách tự động.
@author Công Thành
"""

import requests
import json

## @var BASE_URL
#  @brief HTTP Link dẫn tới API của máy chủ FastAPI ở máy tính cục bộ.
BASE_URL = "http://127.0.0.1:8000"

def print_response(response):
    """
    @brief In ra kết quả phản hồi của Request HTTP gọn gàng, định dạng JSON JSONDecode.
    @param response Biến giữ phiên trả về của thư viện API 'requests'.
    """
    print(f"Mã trạng thái HTTP (Status Code): {response.status_code}")
    try:
        print(json.dumps(response.json(), indent=4, ensure_ascii=False))
    except json.JSONDecodeError:
        print(response.text)
    print("-" * 50)

def test_endpoints():
    """
    @brief Điểm bắt đầu để gửi lần lượt các request giả dạng.
    """
    print("1. Kiểm tra Endpoint Giới Thiệu (GET /)")
    try:
        res = requests.get(f"{BASE_URL}/")
        print_response(res)
    except requests.exceptions.ConnectionError:
        print(f"LỖI KẾT NỐI: Không thể truy cập {BASE_URL}. Vui lòng chạy máy chủ FastAPI 'uvicorn main:app' trước!\n")
        return

    print("2. Kiểm tra Endpoint Trạng Thái (GET /health)")
    res = requests.get(f"{BASE_URL}/health")
    print_response(res)

    print("3. Kiểm tra Endpoint Dự Đoán (POST /predict) - Dữ liệu Hợp lệ (Dịch sang Tiếng Pháp)")

    ## @var test_cases
    #  @brief Danh sách mảng các string cần được AI thực thi dịch.
    test_cases = [
        "Data Science requires critical thinking.",
        "It's okay to feel a little lonely today, it'll be the same tomorrow anyway.",
        "Don't be sad just because you have no money for one day. In the future, there will be plenty more days like that.",
        "I'm not lazy, I'm just on energy-saving mode.",
        "My wallet is like an onion. When I open it, I cry.",
        "If you think you are too small to make a difference, try sleeping with a mosquito.",
        "My favorite team, SK Telecom T1, is number one — no other team is good enough to surpass them.Lee Sang-hyeok(Faker) is the one and only, unmatched in the world."
    ]
    
    for i, sentence in enumerate(test_cases, 1):
        print(f"3.{i} Dịch: '{sentence}'")
        payload = {
            "text": f"translate English to French: {sentence}",
            "max_length": 150
        }
        res = requests.post(f"{BASE_URL}/predict", json=payload)
        print_response(res)

    print("4. Kiểm tra Endpoint Dự Đoán (POST /predict) - THIẾU trường 'text' (Xử lý lỗi)")
    missing_payload = {
        "max_length": 50
    }
    # Yêu cầu này sẽ bị chặn ở ngõ vào bởi Pydantic do thiếu required field
    res = requests.post(f"{BASE_URL}/predict", json=missing_payload)
    print_response(res)

    print("5. Kiểm tra Endpoint Dự Đoán (POST /predict) - Dữ liệu SAI định dạng/giá trị (Xử lý lỗi)")
    empty_text_payload = {
        "text": "", # Vi phạm min_length=1
        "max_length": -10 # Vi phạm giới hạn ge=1 (greater equal 1)
    }
    res = requests.post(f"{BASE_URL}/predict", json=empty_text_payload)
    print_response(res)

if __name__ == "__main__":
    print("======================================================")
    print("            TEST API HUGGING FACE FASTAPI             ")
    print("======================================================\n")
    test_endpoints()
