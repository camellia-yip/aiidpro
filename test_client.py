# 简单的HTTP客户端，用于测试8000端口连接
import http.client
import time

print("=== 测试8000端口连接 ===")

try:
    # 连接到测试服务器
    conn = http.client.HTTPConnection('127.0.0.1', 8000)
    
    # 发送GET请求
    print("发送GET请求到 http://127.0.0.1:8000/")
    conn.request('GET', '/')
    response = conn.getresponse()
    
    # 打印响应状态码和内容
    print(f"状态码: {response.status}")
    print(f"响应内容: {response.read().decode()}")
    
    # 发送POST请求
    print("\n发送POST请求到 http://127.0.0.1:8000/")
    conn.request('POST', '/', '')
    response = conn.getresponse()
    
    # 打印响应状态码和内容
    print(f"状态码: {response.status}")
    print(f"响应内容: {response.read().decode()}")
    
    conn.close()
    print("\n✅ 连接测试成功！8000端口可以正常使用。")
    
except Exception as e:
    print(f"❌ 连接测试失败: {str(e)}")
    import traceback
    traceback.print_exc()