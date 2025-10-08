import requests
import json
import time

# 设置API端点
API_URL = "http://localhost:8000/suggest/"

# 测试联系人ID和场景信息（使用实际存在的联系人）
CONTACT_ID = "test_1"  # 吴京的联系人ID
SCENE = "电影采访场景"

# 测试多轮对话历史
conversation_history = []

# 模拟多轮对话
print("开始测试多轮对话功能...\n")

# 第一轮对话
def run_conversation_round(user_message, round_number):
    global conversation_history
    
    print(f"=== 第{round_number}轮对话 ===")
    print(f"用户: {user_message}")
    
    # 准备请求数据，包含当前对话历史
    print(f"发送的对话历史: {conversation_history}")  # 调试信息
    
    request_data = {
        "message": user_message,
        "contact_id": CONTACT_ID,
        "scene": SCENE,
        "use_api": False,  # 使用Mock模式
        "conversation_history": conversation_history
    }
    
    try:
        # 发送请求到后端API
        response = requests.post(
            API_URL,
            headers={"Content-Type": "application/json"},
            data=json.dumps(request_data)
        )
        
        # 检查响应状态
        if response.status_code == 200:
            data = response.json()
            
            print(f"系统: {data['suggestion']}")
            print(f"生成模式: {data['generation_mode']}")
            print(f"返回的对话历史长度: {len(data.get('conversation_history', []))}\n")
            
            # 更新对话历史，添加当前轮次的消息
            conversation_history.append({"role": "user", "content": user_message})
            conversation_history.append({"role": "assistant", "content": data['suggestion']})
            print(f"更新后的对话历史: {conversation_history}")  # 调试信息
            
            # 只保留最近5轮对话，避免历史过长
            if len(conversation_history) > 10:  # 5轮对话 = 10条消息（用户和系统交替）
                conversation_history = conversation_history[-10:]
        else:
            print(f"请求失败，状态码: {response.status_code}")
            print(f"错误信息: {response.text}\n")
    except Exception as e:
        print(f"请求过程中发生错误: {str(e)}\n")

# 执行多轮对话测试
try:
    # 确保服务已启动
    time.sleep(1)
    
    # 首先开启系统
    print("开启系统...")
    toggle_response = requests.post(
        "http://localhost:8000/toggle/",
        headers={"Content-Type": "application/json"},
        data=json.dumps({"action": "on"})
    )
    if toggle_response.status_code == 200:
        print("系统开启成功！")
    else:
        print(f"系统开启失败，状态码: {toggle_response.status_code}")
        print(f"错误信息: {toggle_response.text}")
    
    time.sleep(1)
    
    # 第一轮：问候
    run_conversation_round("你好，吴京先生！", 1)
    time.sleep(1)
    
    # 第二轮：询问想法
    run_conversation_round("您有什么想法吗？", 2)
    time.sleep(1)
    
    # 第三轮：关于战狼
    run_conversation_round("我拍战狼的时候，坦克是没有后视镜的，黑哥们的语言是不通的", 3)
    time.sleep(1)
    
    # 第四轮：继续采访
    run_conversation_round("您能分享一下拍摄过程中的困难吗？", 4)
    time.sleep(1)
    
    # 第五轮：后续合作
    run_conversation_round("未来有什么新的电影计划吗？", 5)
    
    print("\n多轮对话测试完成！")
except KeyboardInterrupt:
    print("测试被用户中断")