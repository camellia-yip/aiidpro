class TriggerService:
    """触发管理服务"""
    
    def __init__(self):
        # 初始状态为关闭
        self._status = "off"
    
    def toggle(self, action):
        """
        开启/关闭系统
        
        Args:
            action: "on" 或 "off"
        
        Returns:
            dict: 包含操作结果和当前状态的字典
        
        Raises:
            ValueError: 当操作无效时
        """
        if action.lower() == "on":
            self._status = "on"
            return {
                "status": "success", 
                "message": "系统已开启", 
                "current_status": self._status
            }
        elif action.lower() == "off":
            self._status = "off"
            return {
                "status": "success", 
                "message": "系统已关闭", 
                "current_status": self._status
            }
        else:
            raise ValueError("无效的操作，必须是 'on' 或 'off'")
    
    def get_status(self):
        """获取当前系统状态"""
        return {
            "status": self._status,
            "timestamp": self._get_current_timestamp()
        }
    
    def is_enabled(self):
        """检查系统是否已开启"""
        return self._status == "on"
    
    def _get_current_timestamp(self):
        """获取当前时间戳（辅助方法）"""
        import datetime
        return datetime.datetime.now().isoformat()

# 单例模式
trigger_service = TriggerService()
