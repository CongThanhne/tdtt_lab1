"""
@file main.py
@brief Mã nguồn gốc của ứng dụng Web API phục vụ mô hình Hugging Face.
@author Công Thành
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from transformers import T5Tokenizer, T5ForConditionalGeneration

## Khởi tạo ứng dụng FastAPI
app = FastAPI(
    title="Hugging Face Model API",
    description="API phục vụ mô hình google/flan-t5-base cho các tác vụ Text-to-Text",
    version="1.0.0"
)

# Khởi tạo mô hình
try:
    print("Đang khởi tạo mô hình google/flan-t5-base. Vui lòng đợi...")
    
    ## @var tokenizer
    #  @brief Bộ phân giải văn bản (Tokenizer) cho mô hình T5.
    tokenizer = T5Tokenizer.from_pretrained("google/flan-t5-base")
    
    ## @var model
    #  @brief Biến toàn cục chứa kiến trúc mô hình học sâu T5ForConditionalGeneration.
    model = T5ForConditionalGeneration.from_pretrained("google/flan-t5-base")
    print("Tải mô hình thành công!")
    
except Exception as e:
    print(f"Lỗi khi tải mô hình: {e}")
    tokenizer = None
    model = None

## @class PredictRequest
#  @brief Định dạng của dữ liệu đầu vào. Kế thừa từ BaseModel của Pydantic để tự động xác thực.
class PredictRequest(BaseModel):
    ## @var text
    #  @brief Văn bản tiếng Anh đầu vào cần được AI xử lý.
    text: str = Field(
        ..., 
        min_length=1, 
        description="Văn bản cần xử lý (ví dụ: 'translate English to French: Hello')"
    )
    
    ## @var max_length
    #  @brief Giới hạn số lượng tokens tối đa trả ra.
    max_length: int = Field(
        default=50, 
        ge=1, 
        le=512, 
        description="Độ dài tối đa của văn bản sinh ra"
    )

@app.get("/")
async def root():
    """
    @brief Endpoint mặc định trả về thông tin giới thiệu chung.
    @return Dictionary (JSON) chứa thông điệp chào mừng và đường dẫn DOCS.
    """
    return {
        "message": "Chào mừng bạn đến với hệ thống Web API phục vụ mô hình Hugging Face.",
        "model": "google/flan-t5-base",
        "description": "Hệ thống cung cấp dịch vụ máy học qua các tác vụ text(English) to text(French).",
        "docs_url": "/docs"  
    }

@app.get("/health")
async def health_check():
    """
    @brief Endpoint hỗ trợ kiểm tra trạng thái hoạt động của API và mô hình AI.
    @return Thông điệp "healthy" nếu ổn định.
    @exception HTTPException Ném ra mã lỗi 503 nếu mô hình chưa sẵn sàng.
    """
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Mô hình chưa sẵn sàng hoặc tải thất bại.")
    
    return {"status": "healthy"}

@app.post("/predict")
async def predict(request: PredictRequest):
    """
    @brief Thay mặt người dùng giao tiếp với trí tuệ nhân tạo và trả về kết quả dự đoán.
    @param request ([PredictRequest]) Dữ liệu văn bản đã được Pydantic xác nhận tính đúng đắn.
    @return Dữ liệu JSON bao gồm ['input'] và ['output'].
    @exception HTTPException Ném lỗi 500 nếu bộ sinh văn bản HuggingFace gặp rủi ro ngoài ý muốn.
    """
    if model is None or tokenizer is None:
        raise HTTPException(status_code=503, detail="Mô hình hiện không khả dụng.")
    
    try:
        # Thực hiện mã hóa đầu vào (Tokenization)
        input_ids = tokenizer(request.text, return_tensors="pt").input_ids
        
        # Dự đoán kết quả với mô hình
        outputs = model.generate(input_ids, max_length=request.max_length)
        
        # Giải mã kết quả sinh ra thành văn bản con người đọc được
        predicted_text = tokenizer.decode(outputs[0], skip_special_tokens=True)
        
        return {
            "input": request.text,
            "output": predicted_text
        }
    except Exception as e:
        # Xử lý an toàn tránh server sụp đổ
        raise HTTPException(status_code=500, detail=f"Lỗi hệ thống khi dự đoán: {str(e)}")
