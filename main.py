from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.get("/")
async def read_index():
    return FileResponse('index.html')

@app.post("/ai-consultant")
async def ai_consultant(req: ChatRequest):
    msg = req.message.lower()
    
    # Logic tư vấn tự động dựa trên từ khóa
    if "7*4*2.6m" in msg or "phòng sơn" in msg:
        return {"reply": "Với phòng sơn 7x4x2.6m, kỹ thuật Vinasumo tư vấn: Quạt cấp 5.5kW bù áp và Quạt hút 4kW kèm lọc trần F5. Anh cần báo giá chi tiết qua Zalo 0829483868 không ạ?"}
    
    if "1380" in msg or "quạt vuông" in msg:
        return {"reply": "Dòng quạt hút vuông 1380x1380 bên em dùng motor lõi đồng 1.1kW, lưu lượng 44.500 m3/h. Anh cần lắp cho xưởng bao nhiêu m2?"}

    return {"reply": "Chào anh, em là Trợ lý AI Vinasumo. Anh cần tư vấn kỹ thuật hay báo giá sản phẩm nào của Thiên Mã ạ?"}
