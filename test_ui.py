import requests

BASE_URL = "http://127.0.0.1:8000"

# 测试UI访问
def test_ui_access():
    print("====== UI访问测试 ======")
    print(f"测试URL: {BASE_URL}/ui")
    
    try:
        # 发送GET请求到UI页面
        response = requests.get(f"{BASE_URL}/ui", timeout=10)
        
        # 检查响应状态码
        print(f"响应状态码: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ UI页面访问成功!")
            print(f"页面大小: {len(response.content)} 字节")
            print(f"内容类型: {response.headers.get('Content-Type')}")
            print("\n请在浏览器中访问以下地址:")
            print(f"- http://127.0.0.1:8000/ui")
            print(f"- http://localhost:8000/ui")
        else:
            print(f"❌ UI页面访问失败，状态码: {response.status_code}")
            print(f"错误内容: {response.text}")
    
    except requests.exceptions.RequestException as e:
        print(f"❌ 请求异常: {str(e)}")
    
    print("\n====== 测试完成 ======")

if __name__ == "__main__":
    test_ui_access()