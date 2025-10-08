import requests
import time

url = 'http://127.0.0.1:8000/ui'

print(f"正在测试访问: {url}")

try:
    # 发送GET请求到/ui路径
    response = requests.get(url, timeout=5)
    
    # 检查响应状态码
    print(f"响应状态码: {response.status_code}")
    
    # 显示部分响应内容（前200个字符）
    print(f"响应内容预览: {response.text[:200]}...")
    
    # 显示响应头
    print("\n响应头:")
    for key, value in response.headers.items():
        print(f"{key}: {value}")
    
    # 如果访问成功，提供访问方法
    if response.status_code == 200:
        print("\n✅ UI路径访问成功！")
        print("请在浏览器中尝试以下地址:")
        print(f"1. {url}")
        print(f"2. http://localhost:8000/ui")
        
    # 测试根路径
    print("\n正在测试根路径...")
    root_response = requests.get('http://127.0.0.1:8000/', timeout=5)
    print(f"根路径状态码: {root_response.status_code}")
    print(f"根路径响应: {root_response.text}")
    
except requests.exceptions.ConnectionError:
    print("❌ 连接错误: 无法连接到服务器")
except requests.exceptions.Timeout:
    print("❌ 请求超时: 服务器没有及时响应")
except Exception as e:
    print(f"❌ 发生错误: {e}")

print("\n测试完成")