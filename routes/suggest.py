from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import json
import os

router = APIRouter(prefix="/suggest")

# 导入触发服务来管理系统状态
from services.trigger_service import trigger_service
# 导入LLM服务
from services.llm_service import llm_service

# 加载联系人数据
CONTACTS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "contacts.json")

class SuggestRequest(BaseModel):
    contact_id: str
    scene: str
    use_api: bool = False  # 新增参数：是否使用API生成话术
    message: str = ''  # 用户消息，可选
    conversation_history: list = []  # 对话历史，包含之前的用户消息和系统回复

@router.post("/")
def generate_suggestion(request: SuggestRequest):
    """基于场景和人物信息生成合适的提示语"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    try:
        # 读取联系人数据
        with open(CONTACTS_FILE, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            
        # 查找联系人
        contact = next((c for c in contacts if c["contact_id"] == request.contact_id), None)
        
        if contact is None:
            raise HTTPException(status_code=404, detail="未找到该联系人")
        
        # 准备传递给LLM服务的人物档案信息
        profile = {
            "name": contact["name"],
            "tags": contact["tags"],
            "last_meeting": contact["last_meeting"]
        }
        
        # 根据参数决定是否使用API生成话术
        if request.use_api:
            llm_service.enable_api("deepseek")  # 启用DeepSeek API
        else:
            llm_service.disable_api()  # 使用Mock模式
        
        # 调试信息：打印收到的对话历史
        print(f"接收到的对话历史: {request.conversation_history}")
        
        # 调用LLM服务生成建议话术，传入对话历史
        suggestion = llm_service.generate_suggestion(request.scene, profile, request.conversation_history)
        
        return {
            "contact_name": contact["name"],
            "suggestion": suggestion,
            "status": "success",
            "generation_mode": "api" if request.use_api else "mock",
            "conversation_history": request.conversation_history  # 返回更新后的对话历史
        }
        
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="联系人数据文件未找到")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"生成话术时出错: {str(e)}")

@router.post("/settings")
def set_suggestion_settings(use_api: bool = False, api_provider: str = "deepseek"):
    """设置话术生成的参数"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    if use_api:
        success = llm_service.enable_api(api_provider)
        if not success:
            raise HTTPException(status_code=400, detail=f"不支持的API提供商: {api_provider}")
        return {
            "status": "success",
            "message": f"已启用{api_provider} API生成话术",
            "current_settings": {
                "use_api": True,
                "api_provider": api_provider
            }
        }
    else:
        llm_service.disable_api()
        return {
            "status": "success",
            "message": "已切换到Mock模式生成话术",
            "current_settings": {
                "use_api": False
            }
        }
