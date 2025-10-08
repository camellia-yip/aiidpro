from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import random

router = APIRouter(prefix="/scene")

# 导入触发服务来管理系统状态
from services.trigger_service import trigger_service

# Mock阶段：可能的场景和意图列表
POSSIBLE_SCENES = ["会议", "派对", "餐厅", "办公室", "咖啡厅", "健身房"]
POSSIBLE_INTENTS = ["打招呼", "交流", "寻求帮助", "道别", "分享信息"]

class SceneRequest(BaseModel):
    scene_text: str = None  # 可选：手动传入场景文本

@router.post("/")
def analyze_scene(request: SceneRequest):
    """理解当前场景与社交意图"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    # Mock阶段实现：如果提供了scene_text就使用，否则随机选择一个场景
    scene_label = request.scene_text if request.scene_text else random.choice(POSSIBLE_SCENES)
    intent_label = random.choice(POSSIBLE_INTENTS)  # 随机选择一个意图
    
    return {
        "scene_label": scene_label,
        "intent_label": intent_label,
        "status": "success"
    }

@router.get("/list")
def get_scene_list():
    """获取所有可能的场景列表"""
    return {
        "scenes": POSSIBLE_SCENES,
        "intents": POSSIBLE_INTENTS,
        "status": "success"
    }