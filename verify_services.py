"""智能眼镜社交辅助系统 - 核心服务验证脚本"""

# 验证身份解析服务
try:
    print("\n=== 验证身份解析服务 ===")
    from services.profile_service import profile_service
    
    # 获取Alice的档案
    alice_profile = profile_service.get_profile("c_001")
    print(f"Alice的档案: {alice_profile}")
    
    # 获取Bob的档案
    bob_profile = profile_service.get_profile("c_002")
    print(f"Bob的档案: {bob_profile}")
    
    print("✅ 身份解析服务验证通过")
except Exception as e:
    print(f"❌ 身份解析服务验证失败: {str(e)}")

# 验证话术生成服务
try:
    print("\n=== 验证话术生成服务 ===")
    from services.llm_service import llm_service
    
    # 模拟场景和人物信息
    scene = "会议"
    profile = {"name": "Alice", "tags": ["AI", "创业"], "last_meeting": "2025-09-20"}
    
    # 生成建议话术
    suggestion = llm_service.generate_suggestion(scene, profile)
    print(f"生成的话术: {suggestion}")
    
    print("✅ 话术生成服务验证通过")
except Exception as e:
    print(f"❌ 话术生成服务验证失败: {str(e)}")

# 验证场景判断服务
try:
    print("\n=== 验证场景判断服务 ===")
    from services.scene_service import scene_service
    
    # 自动分析场景
    auto_scene = scene_service.analyze_scene()
    print(f"自动分析的场景: {auto_scene}")
    
    # 基于文本分析场景
    text_scene = scene_service.analyze_scene(voice_text="我们在会议室讨论新项目")
    print(f"基于文本分析的场景: {text_scene}")
    
    print("✅ 场景判断服务验证通过")
except Exception as e:
    print(f"❌ 场景判断服务验证失败: {str(e)}")

# 验证面部识别服务
try:
    print("\n=== 验证面部识别服务 ===")
    from services.face_recognition import gface_recognition_service
    
    # 识别已知人脸
    known_face = gface_recognition_service.recognize("", "face_1.jpg")
    print(f"已知人脸识别结果: {known_face}")
    
    # 识别未知人脸
    unknown_face = gface_recognition_service.recognize("", "unknown_face.jpg")
    print(f"未知人脸识别结果: {unknown_face}")
    
    print("✅ 面部识别服务验证通过")
except Exception as e:
    print(f"❌ 面部识别服务验证失败: {str(e)}")

# 验证触发管理服务
try:
    print("\n=== 验证触发管理服务 ===")
    from services.trigger_service import trigger_service
    
    # 开启系统
    turn_on = trigger_service.toggle("on")
    print(f"开启系统: {turn_on}")
    
    # 检查状态
    status = trigger_service.get_status()
    print(f"当前状态: {status}")
    
    # 检查是否已开启
    is_enabled = trigger_service.is_enabled()
    print(f"系统是否已开启: {is_enabled}")
    
    # 关闭系统
    turn_off = trigger_service.toggle("off")
    print(f"关闭系统: {turn_off}")
    
    print("✅ 触发管理服务验证通过")
except Exception as e:
    print(f"❌ 触发管理服务验证失败: {str(e)}")

print("\n=== 验证摘要 ===")
print("核心服务验证完成。如果所有服务都通过验证，您可以通过以下命令启动系统：")
print("uvicorn app:app --reload")
print("然后使用 curl 命令或浏览器访问 API 接口进行测试。")
print("详细使用说明请参考 README.md 文件。")