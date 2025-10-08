import http.client
import json

print("=== 测试API端点 ===")

try:
    # 连接到测试服务器
    conn = http.client.HTTPConnection('127.0.0.1', 8000)
    
    # 测试根路径
    print("\n测试根路径:")
    conn.request('GET', '/')
    response = conn.getresponse()
    print(f"状态码: {response.status}")
    print(f"响应: {response.read().decode()[:200]}...")  # 只打印前200个字符
    
    # 测试toggle status API
    print("\n测试toggle status API:")
    conn.request('GET', '/toggle/status')
    response = conn.getresponse()
    print(f"状态码: {response.status}")
    print(f"响应: {response.read().decode()}")
    
    # 先开启系统
    print("\n开启系统:")
    conn.request('POST', '/toggle/', json.dumps({"action": "on"}), {"Content-Type": "application/json"})
    response = conn.getresponse()
    print(f"状态码: {response.status}")
    print(f"响应: {response.read().decode()}")
    
    # 测试suggest API - 使用有效的contact_id
    print("\n测试suggest API - 使用有效的contact_id (c_001):")
    suggest_data = {
        "contact_id": "c_001",
        "scene": "测试场景",
        "use_api": False
    }
    conn.request('POST', '/suggest/', json.dumps(suggest_data), {"Content-Type": "application/json"})
    response = conn.getresponse()
    print(f"状态码: {response.status}")
    print(f"响应: {response.read().decode()}")
    
    # 关闭连接
    conn.close()
    print("\n✅ API测试完成！")
    
except Exception as e:
    print(f"❌ API测试失败: {str(e)}")
    import traceback
    traceback.print_exc()