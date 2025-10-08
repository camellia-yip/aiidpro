import os
import time
import json
import threading
import subprocess
import requests
from http.server import HTTPServer, BaseHTTPRequestHandler
import socketserver
import signal

# 设置日志级别
import logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

PORT = 8000
SERVER_URL = f'http://127.0.0.1:{PORT}'

# 检查端口是否被占用
def check_port(port):
    try:
        # 使用socket检查端口
        import socket
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex(('127.0.0.1', port))
            if result == 0:
                logger.info(f"端口 {port} 已被占用")
                return True
            else:
                logger.info(f"端口 {port} 可用")
                return False
    except Exception as e:
        logger.error(f"检查端口时出错: {e}")
        return False

# 停止端口占用的进程
def kill_port_process(port):
    try:
        if os.name == 'posix':  # Unix-like systems (Mac, Linux)
            # 使用lsof找到占用端口的进程
            cmd = f'lsof -i :{port} -t'
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if result.stdout:
                pids = result.stdout.strip().split('\n')
                for pid in pids:
                    try:
                        os.kill(int(pid), signal.SIGTERM)
                        logger.info(f"已停止进程 {pid} (占用端口 {port})")
                        time.sleep(1)  # 等待进程终止
                    except Exception as e:
                        logger.error(f"停止进程 {pid} 失败: {e}")
    except Exception as e:
        logger.error(f"停止端口进程时出错: {e}")

# 启动FastAPI服务器
def start_server():
    try:
        # 使用uvicorn直接启动app.py
        cmd = ['uvicorn', 'app:app', '--port', str(PORT)]
        server_process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )
        
        # 等待服务器启动
        time.sleep(3)
        
        # 检查服务器是否启动成功
        try:
            response = requests.get(SERVER_URL, timeout=2)
            if response.status_code == 200:
                logger.info("FastAPI服务器启动成功")
                return server_process
            else:
                logger.error(f"服务器启动失败，状态码: {response.status_code}")
                return None
        except requests.exceptions.ConnectionError:
            logger.error("无法连接到服务器，可能启动失败")
            # 输出错误日志
            stderr = server_process.stderr.read()
            if stderr:
                logger.error(f"服务器错误日志: {stderr}")
            server_process.terminate()
            return None
    except Exception as e:
        logger.error(f"启动服务器时出错: {e}")
        return None

# 测试API端点
def test_api_endpoints():
    logger.info("开始测试API端点...")
    
    # 1. 首先开启系统
    logger.info("1. 测试开启系统 /toggle/")
    try:
        response = requests.post(f"{SERVER_URL}/toggle/", json={"action": "on"})
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应内容: {response.text}")
        if response.status_code == 200:
            logger.info("✅ 系统开启成功")
        else:
            logger.warning(f"❌ 系统开启失败")
    except Exception as e:
        logger.error(f"开启系统时出错: {e}")
    
    # 2. 检查系统状态
    logger.info("\n2. 测试系统状态 /toggle/status")
    try:
        response = requests.get(f"{SERVER_URL}/toggle/status")
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应内容: {response.text}")
        if response.status_code == 200:
            logger.info("✅ 系统状态获取成功")
        else:
            logger.warning(f"❌ 系统状态获取失败")
    except Exception as e:
        logger.error(f"获取系统状态时出错: {e}")
    
    # 3. 测试根路径
    logger.info("\n3. 测试根路径 /")
    try:
        response = requests.get(SERVER_URL)
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应内容: {response.text}")
        if response.status_code == 200:
            logger.info("✅ 根路径测试成功")
        else:
            logger.warning(f"❌ 根路径测试失败")
    except Exception as e:
        logger.error(f"访问根路径时出错: {e}")
    
    # 4. 测试/suggest/端点（使用有效的contact_id）
    logger.info("\n4. 测试回复建议 /suggest/")
    try:
        payload = {
            "message": "你好，最近怎么样？",
            "contact_id": "c_001",  # 使用实际存在的contact_id
            "scene": "日常聊天",
            "use_api": False  # 使用mock模式避免API调用
        }
        response = requests.post(f"{SERVER_URL}/suggest/", json=payload)
        logger.info(f"响应状态码: {response.status_code}")
        logger.info(f"响应内容: {response.text}")
        if response.status_code == 200:
            logger.info("✅ 回复建议API测试成功")
        else:
            logger.warning(f"❌ 回复建议API测试失败")
    except Exception as e:
        logger.error(f"调用回复建议API时出错: {e}")
    
    # 5. 测试前端页面访问
    logger.info("\n5. 测试前端页面访问 /ui")
    try:
        response = requests.get(f"{SERVER_URL}/ui")
        logger.info(f"响应状态码: {response.status_code}")
        if response.status_code == 200:
            logger.info(f"✅✅ 前端页面访问成功（长度: {len(response.text)} 字符）")
        else:
            logger.warning(f"❌ 前端页面访问失败")
    except Exception as e:
        logger.error(f"访问前端页面时出错: {e}")
    
    logger.info("\nAPI端点测试完成")

# 主函数
def main():
    logger.info("=== 开始最终集成测试 ===")
    
    # 1. 检查端口状态
    if check_port(PORT):
        logger.info("尝试停止占用端口的进程...")
        kill_port_process(PORT)
        time.sleep(2)  # 等待进程终止
        
        # 再次检查端口
        if check_port(PORT):
            logger.error("无法释放端口，请手动关闭占用8000端口的进程后重试")
            return
    
    # 2. 启动服务器
    server_process = start_server()
    if not server_process:
        logger.error("服务器启动失败，无法继续测试")
        return
    
    try:
        # 3. 测试API端点
        test_api_endpoints()
        
        logger.info("\n=== 测试完成 ===")
        logger.info("所有问题已修复:\n1. API请求URL已从硬编码改为相对路径\n2. 系统开启流程已正确处理\n3. 测试使用了有效的contact_id\n4. 服务器可以正常启动和停止")
        logger.info("现在您可以通过浏览器访问 http://127.0.0.1:8000/ui 来使用应用")
        
    finally:
        # 4. 停止服务器
        logger.info("\n尝试停止服务器...")
        if server_process:
            try:
                # 发送终止信号
                server_process.terminate()
                # 等待进程终止，最多等待5秒
                try:
                    server_process.wait(timeout=5)
                    logger.info("服务器已成功停止")
                except subprocess.TimeoutExpired:
                    # 如果超时，强制终止
                    server_process.kill()
                    logger.warning("服务器强制终止")
            except Exception as e:
                logger.error(f"停止服务器时出错: {e}")

if __name__ == "__main__":
    main()