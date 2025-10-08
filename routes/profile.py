from fastapi import APIRouter, HTTPException, Body
from pydantic import BaseModel
from typing import List
import json
import os

router = APIRouter(prefix="/profile")

# 导入触发服务来管理系统状态
from services.trigger_service import trigger_service

# 加载联系人数据
CONTACTS_FILE = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "contacts.json")

# 定义联系人模型
class ContactModel(BaseModel):
    contact_id: str
    name: str
    tags: List[str] = []
    last_meeting: str

@router.get("/{contact_id}")
def get_contact_profile(contact_id: str):
    """根据contact_id查询人物档案"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    try:
        # 读取联系人数据
        with open(CONTACTS_FILE, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            
        # 查找联系人
        contact = next((c for c in contacts if c["contact_id"] == contact_id), None)
        
        if contact is None:
            raise HTTPException(status_code=404, detail="未找到该联系人")
        
        # 返回需要的信息
        return {
            "name": contact["name"],
            "tags": contact["tags"],
            "last_meeting": contact["last_meeting"],
            "status": "success"
        }
        
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="联系人数据文件未找到")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"查询档案时出错: {str(e)}")

@router.post("/")
def create_contact_profile(contact: ContactModel = Body(...)):
    """创建新的联系人档案"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    try:
        # 确保data目录存在
        data_dir = os.path.dirname(CONTACTS_FILE)
        if not os.path.exists(data_dir):
            os.makedirs(data_dir)
        
        # 读取现有联系人数据，如果文件不存在则创建空列表
        contacts = []
        if os.path.exists(CONTACTS_FILE):
            with open(CONTACTS_FILE, "r", encoding="utf-8") as f:
                contacts = json.load(f)
                
        # 检查联系人ID是否已存在
        if any(c["contact_id"] == contact.contact_id for c in contacts):
            raise HTTPException(status_code=400, detail=f"联系人ID '{contact.contact_id}' 已存在")
        
        # 添加新联系人
        new_contact = contact.dict()
        contacts.append(new_contact)
        
        # 保存更新后的联系人数据
        with open(CONTACTS_FILE, "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
        
        return {
            "message": "联系人档案创建成功",
            "contact_id": contact.contact_id,
            "status": "success"
        }
        
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="联系人数据文件未找到")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"创建联系人档案时出错: {str(e)}")

@router.delete("/{contact_id}")
def delete_contact_profile(contact_id: str):
    """删除指定的联系人档案"""
    # 检查系统是否开启
    if not trigger_service.is_enabled():
        raise HTTPException(status_code=403, detail="系统未开启，请先开启系统")
    
    try:
        # 导入profile_service
        from services.profile_service import profile_service
        
        # 调用profile_service删除联系人
        success = profile_service.delete_profile(contact_id)
        
        if success:
            return {
                "message": f"联系人档案{contact_id}已成功删除",
                "status": "success"
            }
        else:
            raise HTTPException(status_code=400, detail="删除联系人失败")
            
    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="联系人数据文件未找到")
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"删除联系人档案时出错: {str(e)}")