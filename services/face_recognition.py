class FaceRecognitionService:
    """面部识别服务"""
    
    def __init__(self):
        # Mock阶段：使用静态字典模拟人脸与ID映射
        self.mock_face_data = {
            "face_1.jpg": {"contact_id": "c_001", "confidence": 0.95},
            "face_2.jpg": {"contact_id": "c_002", "confidence": 0.92},
        }
    
    def recognize(self, image_data, image_name="unknown_face.jpg"):
        """
        识别当前画面中的人物
        
        Args:
            image_data: 图像数据（base64或文件路径）
            image_name: Mock时使用的图像名称
        
        Returns:
            dict: 包含contact_id和confidence的字典
        """
        # Mock阶段：忽略实际图像数据，仅使用image_name作为键查找
        if image_name in self.mock_face_data:
            return self.mock_face_data[image_name]
        else:
            return {"contact_id": "unknown", "confidence": 0.0}
    
    def is_confident(self, confidence):
        """判断识别结果是否足够可信"""
        return confidence > 0.8
    
    def add_face(self, face_id, contact_id):
        """添加新的人脸映射（预留接口）"""
        self.mock_face_data[face_id] = {"contact_id": contact_id, "confidence": 1.0}
        return True

# 单例模式
gface_recognition_service = FaceRecognitionService()