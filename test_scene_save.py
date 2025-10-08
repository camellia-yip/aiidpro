import requests
import sqlite3
import json
import os

# 定义测试URL
BASE_URL = "http://localhost:8000"

# 测试场景名称
TEST_SCENE = "测试会议场景"
TEST_CONTACT_ID = "test_1"

# 确保系统已开启
def ensure_system_enabled():
    print("检查系统状态...")
    response = requests.post(f"{BASE_URL}/toggle/", json={"action": "status"})
    status = response.json()
    print(f"当前系统状态: {status}")
    
    if not status.get("enabled", False):
        print("开启系统...")
        requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
        print("系统已开启")

# 调用suggest API，传入场景信息
def call_suggest_api():
    print(f"\n调用suggest API，传入场景: {TEST_SCENE}")
    payload = {
        "contact_id": TEST_CONTACT_ID,
        "scene": TEST_SCENE,
        "use_api": False,
        "message": "你好，很高兴见到你！"
    }
    
    response = requests.post(f"{BASE_URL}/suggest/", json=payload)
    
    if response.status_code == 200:
        result = response.json()
        print(f"API调用成功！")
        print(f"生成的建议: {result.get('suggestion')}")
        print(f"生成模式: {result.get('generation_mode')}")
    else:
        print(f"API调用失败: {response.status_code}")
        print(f"错误信息: {response.text}")

# 检查数据库中是否存储了场景信息
def check_database_for_scene():
    print("\n检查数据库中是否存储了场景信息...")
    
    # 连接到数据库
    try:
        conn = sqlite3.connect('app.db')
        cursor = conn.cursor()
        
        # 查询interactions表
        cursor.execute("SELECT * FROM interactions ORDER BY timestamp DESC LIMIT 1;")
        row = cursor.fetchone()
        
        if row:
            print(f"最新的交互记录: {row}")
            # 检查场景字段是否包含测试场景
            scene = row[2]  # scene字段在第3列（索引为2）
            print(f"记录的场景: {scene}")
            if scene == TEST_SCENE:
                print("✓ 场景信息已成功保存到数据库！")
            else:
                print("✗ 数据库中的场景信息与测试场景不匹配")
        else:
            print("✗ interactions表中没有找到记录")
        
        conn.close()
    except Exception as e:
        print(f"查询数据库时出错: {str(e)}")

# 检查contacts.json文件中的信息
def check_contacts_file():
    print("\n检查contacts.json文件中的联系人信息...")
    
    try:
        with open('data/contacts.json', 'r', encoding='utf-8') as f:
            contacts = json.load(f)
            
        # 查找测试联系人
        contact = next((c for c in contacts if c["contact_id"] == TEST_CONTACT_ID), None)
        
        if contact:
            print(f"找到联系人: {contact}")
            print(f"联系人名称: {contact.get('name')}")
            print(f"标签: {contact.get('tags')}")
        else:
            print(f"✗ 未找到ID为{TEST_CONTACT_ID}的联系人")
    except Exception as e:
        print(f"读取contacts.json文件时出错: {str(e)}")

# 主函数
if __name__ == "__main__":
    print("===== 场景信息存储测试 =====")
    ensure_system_enabled()
    call_suggest_api()
    check_database_for_scene()
    check_contacts_file()
    print("\n===== 测试完成 =====")