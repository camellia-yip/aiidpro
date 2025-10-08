import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000"

# 测试函数
def test_complete_workflow():
    print("\n====== 智能眼镜社交辅助系统 完整集成测试 ======")
    print(f"测试目标: {BASE_URL}")
    
    # 1. 获取系统状态
    print("\n1. 获取系统初始状态...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 2. 开启系统
    print("\n2. 开启系统...")
    try:
        response = requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 3. 验证系统已开启
    print("\n3. 验证系统状态...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
        if response.json().get("status") != "on":
            print("   警告: 系统未能成功开启")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 4. 生成回复建议 - Mock模式
    print("\n4. 测试Mock模式生成回复建议...")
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
    
    # 5. 生成回复建议 - API模式
    print("\n5. 测试API模式生成回复建议...")
    try:
        payload = {
            "contact_id": "c_002",
            "scene": "咖啡厅",
            "use_api": True
        }
        response = requests.post(f"{BASE_URL}/suggest/", json=payload)
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 6. 测试前端UI访问
    print("\n6. 测试前端UI访问...")
    try:
        response = requests.get(f"{BASE_URL}/ui")
        print(f"   状态码: {response.status_code}")
        print(f"   页面大小: {len(response.content)} 字节")
        print(f"   页面内容类型: {response.headers.get('Content-Type')}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 7. 关闭系统
    print("\n7. 关闭系统...")
    try:
        response = requests.post(f"{BASE_URL}/toggle/", json={"action": "off"})
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    # 8. 验证系统已关闭
    print("\n8. 验证系统已关闭...")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"   状态码: {response.status_code}")
        print(f"   响应内容: {response.json()}")
        if response.json().get("status") != "off":
            print("   警告: 系统未能成功关闭")
    except Exception as e:
        print(f"   错误: {str(e)}")
    
    print("\n====== 完整集成测试完成 ======")

if __name__ == "__main__":
    test_complete_workflow()