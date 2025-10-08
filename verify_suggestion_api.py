import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# 测试函数
def verify_suggestion_api():
    print("====== 回复建议API 验证测试 ======")
    
    # 1. 确保系统已开启
    print("1. 检查系统状态...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        status = response.json().get("status", "off")
        print(f"   当前系统状态: {status}")
        
        if status != "on":
            print("   系统未开启，尝试开启...")
            response = requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
            print(f"   开启系统响应: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 2. 测试回复建议API
    print("\n2. 测试回复建议API (Mock模式)...")
    try:
        payload = {
            "contact_id": "c_001",
            "scene": "公司会议室",
            "message": "你好，最近怎么样？",
            "use_api": False
        }
        response = requests.post(f"{BASE_URL}/suggest/", json=payload)
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 3. 测试API模式
    print("\n3. 测试回复建议API (API模式)...")
    try:
        payload = {
            "contact_id": "c_002",
            "scene": "咖啡厅",
            "message": "今天天气不错！",
            "use_api": True
        }
        response = requests.post(f"{BASE_URL}/suggest/", json=payload)
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    print("\n====== 验证测试完成 ======")

if __name__ == "__main__":
    verify_suggestion_api()