import requests
import json

BASE_URL = "http://127.0.0.1:8000"

# 测试函数
def test_toggle_api():
    print("\n=== 测试 /toggle/ API ===")
    
    # 先获取当前状态
    print("1. 获取当前系统状态...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 开启系统
    print("\n2. 尝试开启系统...")
    try:
        response = requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 再次获取状态确认
    print("\n3. 确认系统状态...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")

def test_suggest_api():
    print("\n=== 测试 /suggest/ API ===")
    
    # 使用Mock模式测试
    print("1. 使用Mock模式生成回复建议...")
    try:
        payload = {
            "contact_id": "c_001",
            "scene": "公司会议室",
            "use_api": False
        }
        response = requests.post(f"{BASE_URL}/suggest/", json=payload)
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 使用API模式测试（即使没有API密钥也应该返回默认回复）
    print("\n2. 使用API模式生成回复建议...")
    try:
        payload = {
            "contact_id": "c_001",
            "scene": "公司会议室",
            "use_api": True
        }
        response = requests.post(f"{BASE_URL}/suggest/", json=payload)
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")

def main():
    print("====== 智能眼镜社交辅助系统 API 修复测试 ======")
    print(f"测试目标: {BASE_URL}")
    
    # 测试系统开关API
    test_toggle_api()
    
    # 测试回复建议API
    test_suggest_api()
    
    print("\n====== 测试完成 ======")

if __name__ == "__main__":
    main()