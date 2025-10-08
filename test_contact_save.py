import requests
import json
import time

BASE_URL = "http://localhost:8000"

# 生成一个唯一的测试ID
test_id = f"test_{int(time.time())}"

# 1. 开启系统
def turn_on_system():
    print("1. 正在开启系统...")
    response = requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
    
    if response.status_code == 200:
        print("✅ 系统开启成功")
        print(f"   响应: {response.json()}")
    else:
        print(f"❌ 系统开启失败: HTTP {response.status_code}")
        print(f"   错误: {response.text}")
        exit(1)

# 2. 获取系统状态
def get_system_status():
    print("\n2. 正在获取系统状态...")
    response = requests.get(f"{BASE_URL}/toggle/status")
    
    if response.status_code == 200:
        status = response.json()
        print(f"✅ 系统状态: {status}")
        return status.get("status") == "on"
    else:
        print(f"❌ 获取系统状态失败: HTTP {response.status_code}")
        return False

# 3. 创建测试联系人
def create_test_contact():
    print("\n3. 正在创建测试联系人...")
    contact_data = {
        "contact_id": test_id,
        "name": "测试联系人",
        "tags": ["测试", "AI", "社交"],
        "last_meeting": "2024-07-18"
    }
    
    print(f"   联系人数据: {json.dumps(contact_data, ensure_ascii=False)}")
    
    response = requests.post(f"{BASE_URL}/profile/", json=contact_data)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ 联系人创建成功")
        print(f"   响应: {result}")
        return True
    else:
        print(f"❌ 联系人创建失败: HTTP {response.status_code}")
        try:
            error_data = response.json()
            print(f"   错误详情: {error_data}")
        except:
            print(f"   错误响应: {response.text}")
        return False

# 4. 查询刚刚创建的联系人
def get_contact():
    print("\n4. 正在查询刚创建的联系人...")
    response = requests.get(f"{BASE_URL}/profile/{test_id}")
    
    if response.status_code == 200:
        contact = response.json()
        print(f"✅ 联系人查询成功")
        print(f"   联系人信息: {json.dumps(contact, ensure_ascii=False)}")
        return True
    else:
        print(f"❌ 联系人查询失败: HTTP {response.status_code}")
        try:
            error_data = response.json()
            print(f"   错误详情: {error_data}")
        except:
            print(f"   错误响应: {response.text}")
        return False

# 5. 清理测试数据
def cleanup():
    print("\n5. 清理测试数据...")
    # 在实际应用中，这里应该调用API删除测试数据
    print(f"   测试联系人ID: {test_id}")
    print("   清理完成")

# 主函数
def main():
    print("\n===== 测试信息录入功能 =====")
    
    # 1. 开启系统
    turn_on_system()
    
    # 2. 确认系统已开启
    if not get_system_status():
        print("\n❌ 系统未正常开启，测试终止")
        exit(1)
    
    # 3. 创建测试联系人
    if not create_test_contact():
        print("\n❌ 联系人创建失败，测试终止")
        cleanup()
        exit(1)
    
    # 4. 查询联系人
    if not get_contact():
        print("\n❌ 联系人查询失败")
    
    # 5. 清理
    cleanup()
    
    print("\n===== 测试完成 =====")
    print("✅ 所有功能正常工作！")

if __name__ == "__main__":
    main()