import random

class SceneService:
    """场景与意图判断服务"""
    
    def __init__(self):
        # 可能的场景和意图列表
        self.possible_scenes = ["会议", "派对", "餐厅", "办公室", "咖啡厅", "健身房"]
        self.possible_intents = ["打招呼", "交流", "寻求帮助", "道别", "分享信息"]
    
    def analyze_scene(self, voice_text=None, gps=None, time=None, history=None):
        """
        理解当前场景与社交意图
        
        Args:
            voice_text: 语音识别文本
            gps: GPS位置信息
            time: 当前时间
            history: 历史记录
        
        Returns:
            dict: 包含scene_label和intent_label的字典
        """
        # Mock阶段实现：如果提供了语音文本，尝试从文本中提取场景信息
        # 否则随机选择一个场景
        scene_label = self._extract_scene_from_text(voice_text) if voice_text else random.choice(self.possible_scenes)
        intent_label = random.choice(self.possible_intents)  # 随机选择一个意图
        
        return {
            "scene_label": scene_label,
            "intent_label": intent_label
        }
    
    def _extract_scene_from_text(self, text):
        """从文本中提取场景信息（简单实现）"""
        # 简单的关键词匹配
        scene_keywords = {
            "会议": ["meeting", "会议", "讨论", "项目"],
            "派对": ["party", "派对", "聚会", "庆祝"],
            "餐厅": ["restaurant", "餐厅", "吃饭", "午餐", "晚餐"],
            "办公室": ["office", "办公室", "工作", "上班"],
            "咖啡厅": ["cafe", "咖啡", "星巴克", "瑞幸"],
            "健身房": ["gym", "健身", "运动", "锻炼"]
        }
        
        text_lower = text.lower()
        for scene, keywords in scene_keywords.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    return scene
        
        # 没有匹配到任何场景关键词，返回默认场景
        return "办公室"
    
    def get_possible_scenes(self):
        """获取所有可能的场景列表"""
        return self.possible_scenes
    
    def get_possible_intents(self):
        """获取所有可能的意图列表"""
        return self.possible_intents

# 单例模式
scene_service = SceneService()