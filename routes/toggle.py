from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/toggle")

# 使用trigger_service来管理系统状态
from services.trigger_service import trigger_service

class ToggleRequest(BaseModel):
    action: str  # "on" 或 "off"

@router.post("/")
def toggle_system(request: ToggleRequest):
    """开启/关闭系统"""
    try:
        result = trigger_service.toggle(request.action)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/status")
def get_system_status():
    """获取当前系统状态"""
    return trigger_service.get_status()
