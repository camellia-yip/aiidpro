# 修复和测试脚本 - 先开启系统再测试其他端点
import os
import sys
import requests
import time
import signal

BASE_URL = "http://127.0.0.1:8000"

print("=== 智能眼镜社交辅助系统修复和测试工具 ===")

# 检查8000端口是否被占用
def check_port_usage():
    try:
        # 尝试连接到8000端口
        response = requests.get(f"{BASE_URL}/", timeout=2)
        print(f"✅ 8000端口已被占用，当前服务状态码: {response.status_code}")
        return True
    except requests.exceptions.RequestException:
        print("❌ 8000端口未被占用")
        return False

# 启动FastAPI服务器
def start_server():
    print("\n尝试启动FastAPI服务器...")
    
    # 检查是否有进程占用8000端口
    try:
        import subprocess
        
        # 查找并杀死占用8000端口的进程
        print("检查并清理占用8000端口的进程...")
        lsof_result = subprocess.run(["lsof", "-i:8000"], capture_output=True, text=True)
        if lsof_result.returncode == 0:
            for line in lsof_result.stdout.splitlines()[1:]:  # 跳过标题行
                try:
                    pid = int(line.split()[1])
                    print(f"杀死进程 {pid}...")
                    os.kill(pid, signal.SIGKILL)
                except Exception as e:
                    print(f"杀死进程失败: {str(e)}")
        
        # 启动服务器
        print("启动FastAPI服务器...")
        server_process = subprocess.Popen(
            ["uvicorn", "app:app", "--reload"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # 等待服务器启动
        time.sleep(3)
        
        # 检查服务器是否启动成功
        try:
            response = requests.get(f"{BASE_URL}/", timeout=2)
            print(f"✅ 服务器启动成功，状态码: {response.status_code}")
            return server_process
        except requests.exceptions.RequestException:
            print("❌ 服务器启动失败，无法连接")
            # 输出服务器错误日志
            if server_process.stderr:
                print("服务器错误日志:")
                for line in server_process.stderr.readlines():
                    print(line.strip())
            server_process.kill()
            return None
            
    except Exception as e:
        print(f"❌ 启动服务器时发生异常: {str(e)}")
        import traceback
        traceback.print_exc()
        return None

# 测试API端点
def test_endpoints():
    print("\n=== 开始测试API端点 ===")
    
    # 1. 首先开启系统
    print("\n1. 测试开启系统 /toggle/")
    try:
        response = requests.post(f"{BASE_URL}/toggle/", json={"action": "on"})
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("✅ 系统开启成功")
        else:
            print("❌ 系统开启失败")
            return False
            
    except Exception as e:
        print(f"❌ 请求异常: {str(e)}")
        return False
    
    # 2. 获取系统状态
    print("\n2. 测试获取系统状态 /toggle/status")
    try:
        response = requests.get(f"{BASE_URL}/toggle/status")
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("✅ 获取系统状态成功")
        else:
            print("❌ 获取系统状态失败")
            
    except Exception as e:
        print(f"❌ 请求异常: {str(e)}")
    
    # 3. 测试suggest API
    print("\n3. 测试话术生成 /suggest/")
    try:
        response = requests.post(f"{BASE_URL}/suggest/", json={
            "contact_id": "test_1",
            "scene": "测试场景",
            "use_api": False,
            "message": "你好"
        })
        print(f"状态码: {response.status_code}")
        print(f"响应内容: {response.text}")
        
        if response.status_code == 200:
            print("✅ 话术生成成功")
        else:
            print("❌ 话术生成失败")
            
    except Exception as e:
        print(f"❌ 请求异常: {str(e)}")
    
    print("\n=== API端点测试完成 ===")
    return True

# 测试前端页面访问
def test_frontend():
    print("\n=== 测试前端页面访问 ===")
    
    # 测试访问UI路径
    ui_url = f"{BASE_URL}/ui"
    print(f"测试访问前端页面: {ui_url}")
    try:
        response = requests.get(ui_url, timeout=5)
        print(f"状态码: {response.status_code}")
        
        if response.status_code == 200:
            print(f"✅ 前端页面访问成功，页面长度: {len(response.text)} 字符")
            print(f"请在浏览器中访问: {ui_url}")
        else:
            print("❌ 前端页面访问失败")
            
    except Exception as e:
        print(f"❌ 访问异常: {str(e)}")

# 主函数
def main():
    print("1. 检查端口状态")
    port_used = check_port_usage()
    
    server_process = None
    if not port_used:
        print("2. 启动服务器")
        server_process = start_server()
        if not server_process:
            print("❌ 无法启动服务器，测试终止")
            sys.exit(1)
    
    try:
        print("3. 测试API端点")
        test_success = test_endpoints()
        
        print("4. 测试前端页面")
        test_frontend()
        
        print("\n=== 测试完成 ===")
        print("\n修复建议:")
        print("1. 系统需要先开启才能使用/suggest/等功能API")
        print("2. 静态文件已从根路径('/')调整到'/ui'路径")
        print("3. 请在浏览器中访问 http://127.0.0.1:8000/ui 来使用系统")
        
    except KeyboardInterrupt:
        print("\n测试被用户中断")
    finally:
        # 优雅地关闭服务器
        if server_process:
            print("\n尝试优雅关闭服务器...")
            try:
                # 先通过API关闭系统
                requests.post(f"{BASE_URL}/toggle/", json={"action": "off"}, timeout=2)
            except:
                pass
                
            # 然后终止进程
            server_process.terminate()
            try:
                server_process.wait(timeout=2)
                print("✅ 服务器已成功关闭")
            except subprocess.TimeoutExpired:
                print("⚠️ 服务器关闭超时，强制终止")
                server_process.kill()

if __name__ == "__main__":
    main()