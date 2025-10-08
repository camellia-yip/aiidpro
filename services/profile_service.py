import json
import os

class ProfileService:
    """身份解析服务"""
    
    def __init__(self):
        # 设置联系人数据文件路径
        self.contacts_file = os.path.join(
            os.path.dirname(os.path.dirname(__file__)), 
            "data", 
            "contacts.json"
        )
        
    def get_profile(self, contact_id):
        """
        根据contact_id查询人物档案
        
        Args:
            contact_id: 联系人ID
        
        Returns:
            dict: 包含name, tags, last_meeting的字典
        
        Raises:
            FileNotFoundError: 当联系人数据文件未找到时
            ValueError: 当未找到指定的联系人时
        """
        # 检查文件是否存在
        if not os.path.exists(self.contacts_file):
            raise FileNotFoundError("联系人数据文件未找到")
        
        # 读取联系人数据
        with open(self.contacts_file, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            
        # 查找联系人
        contact = next((c for c in contacts if c["contact_id"] == contact_id), None)
        
        if contact is None:
            raise ValueError(f"未找到ID为{contact_id}的联系人")
        
        # 返回所需信息
        return {
            "name": contact["name"],
            "tags": contact["tags"],
            "last_meeting": contact["last_meeting"]
        }
    
    def get_all_profiles(self):
        """获取所有联系人档案"""
        if not os.path.exists(self.contacts_file):
            return []
        
        with open(self.contacts_file, "r", encoding="utf-8") as f:
            return json.load(f)
    
    def update_profile(self, contact_id, name=None, tags=None, last_meeting=None):
        """更新联系人档案（预留接口）"""
        if not os.path.exists(self.contacts_file):
            raise FileNotFoundError("联系人数据文件未找到")
        
        with open(self.contacts_file, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            
        contact_index = next((i for i, c in enumerate(contacts) if c["contact_id"] == contact_id), None)
        
        if contact_index is None:
            raise ValueError(f"未找到ID为{contact_id}的联系人")
        
        # 更新信息
        if name is not None:
            contacts[contact_index]["name"] = name
        if tags is not None:
            contacts[contact_index]["tags"] = tags
        if last_meeting is not None:
            contacts[contact_index]["last_meeting"] = last_meeting
        
        # 保存更新后的数据
        with open(self.contacts_file, "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
        
        return True
        
    def delete_profile(self, contact_id):
        """
        删除指定联系人档案
        
        Args:
            contact_id: 联系人ID
        
        Returns:
            bool: 删除是否成功
        
        Raises:
            FileNotFoundError: 当联系人数据文件未找到时
            ValueError: 当未找到指定的联系人时
        """
        if not os.path.exists(self.contacts_file):
            raise FileNotFoundError("联系人数据文件未找到")
        
        with open(self.contacts_file, "r", encoding="utf-8") as f:
            contacts = json.load(f)
            
        # 过滤掉要删除的联系人
        original_length = len(contacts)
        contacts = [c for c in contacts if c["contact_id"] != contact_id]
        
        # 检查是否找到了联系人
        if len(contacts) == original_length:
            raise ValueError(f"未找到ID为{contact_id}的联系人")
        
        # 保存更新后的数据
        with open(self.contacts_file, "w", encoding="utf-8") as f:
            json.dump(contacts, f, ensure_ascii=False, indent=2)
        
        return True

# 单例模式
profile_service = ProfileService()