import requests
import json

# 测试URL
base_url = "http://localhost:8000"

# 首先确保系统已开启
def turn_on_system():
    try:
        response = requests.post(f"{base_url}/toggle/", json={"action": "on"})
        print(f"系统开启响应: {response.status_code}, {response.json()}")
        return True
    except Exception as e:
        print(f"开启系统失败: {e}")
        return False

# 测试创建联系人
def test_create_contact():
    # 测试数据
    test_contact = {
        "contact_id": "test_user_1",
        "name": "测试用户",
        "tags": ["测试", "开发"],
        "last_meeting": "2025-10-05"
    }
    
    try:
        print(f"\n测试创建联系人: {test_contact['name']}")
        response = requests.post(f"{base_url}/profile/", json=test_contact)
        
        print(f"POST /profile/ 响应状态码: {response.status_code}")
        print(f"POST /profile/ 响应内容: {response.json()}")
        
        if response.status_code == 200:
            # 验证创建成功后能否查询到
            get_response = requests.get(f"{base_url}/profile/{test_contact['contact_id']}")
            print(f"GET /profile/{test_contact['contact_id']} 响应状态码: {get_response.status_code}")
            print(f"GET /profile/{test_contact['contact_id']} 响应内容: {get_response.json()}")
            return True
        return False
    except Exception as e:
        print(f"测试创建联系人失败: {e}")
        return False

# 主测试函数
def main():
    print("=== 测试联系人API ===")
    
    # 开启系统
    if not turn_on_system():
        print("系统开启失败，测试终止")
        return
    
    # 测试创建联系人
    test_create_contact()
    
    print("\n=== 测试完成 ===")

if __name__ == "__main__":
    main()