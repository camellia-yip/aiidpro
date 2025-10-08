from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import base64

router = APIRouter(prefix="/recognize")

# 使用trigger_service检查系统状态
from services.trigger_service import trigger_service
# 导入面部识别服务
from services.face_recognition import gface_recognition_service

# Mock阶段：使用静态字典模拟面部识别
MOCK_FACE_RECOGNITION = {
    "face_1.jpg": {"contact_id": "c_001", "confidence": 0.95},
    "face_2.jpg": {"contact_id": "c_002", "confidence": 0.92},
    "unknown_face.jpg": {"contact_id": "unknown", "confidence": 0.3}
}

class FaceRecognitionRequest(BaseModel):
    image: str  # base64编码的图像
    image_name: str = "unknown_face.jpg"  # Mock时使用的图像名称

@router.post("/")
def recognize_face(request: FaceRecognitionRequest):
    """识别画面中的人物"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    # Mock实现：使用image_name作为键查找
    result = MOCK_FACE_RECOGNITION.get(request.image_name, {
        "contact_id": "unknown", 
        "confidence": 0.0
    })
    
    return {
        "contact_id": result["contact_id"],
        "confidence": result["confidence"],
        "status": "success"
    }