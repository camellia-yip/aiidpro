# 详细的FastAPI应用测试脚本
import sys
import os
import logging
import uvicorn
import asyncio
import requests
from concurrent.futures import ThreadPoolExecutor

# 配置日志
logging.basicConfig(level=logging.DEBUG, 
                   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def run_server():
    """在单独线程中运行FastAPI服务器"""
    try:
        uvicorn.run(
            "app:app", 
            host="127.0.0.1", 
            port=8000, 
            reload=False,
            log_level="debug"
        )
    except Exception as e:
        logger.error(f"服务器运行异常: {str(e)}")
        import traceback
        traceback.print_exc()

async def test_endpoints():
    """测试API端点"""
    logger.info("开始测试API端点...")
    
    # 等待服务器启动
    await asyncio.sleep(2)
    
    endpoints_to_test = [
        ("GET", "/", {}, 200),
        ("POST", "/toggle/", {"action": "status"}, 200),
        ("GET", "/toggle/status", {}, 200),
        ("POST", "/suggest/", {
            "contact_id": "test_1",
            "scene": "测试场景",
            "use_api": False
        }, 200)
    ]
    
    for method, endpoint, data, expected_status in endpoints_to_test:
        url = f"http://127.0.0.1:8000{endpoint}"
        logger.info(f"测试 {method} {url}")
        
        try:
            if method == "GET":
                response = requests.get(url, timeout=5)
            elif method == "POST":
                response = requests.post(url, json=data, timeout=5)
            
            logger.info(f"响应状态码: {response.status_code}")
            logger.info(f"响应内容: {response.text}")
            
            if response.status_code == expected_status:
                logger.info(f"✅ 测试通过: {method} {endpoint}")
            else:
                logger.warning(f"❌ 测试失败: {method} {endpoint}，期望状态码 {expected_status}，实际状态码 {response.status_code}")
                
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ 请求异常: {method} {endpoint}，错误: {str(e)}")
        except Exception as e:
            logger.error(f"❌ 未知异常: {method} {endpoint}，错误: {str(e)}")
    
    logger.info("API端点测试完成")

async def main():
    """主函数"""
    logger.info("开始详细测试...")
    
    # 首先尝试导入app模块
    try:
        import app
        logger.info("✅ 成功导入app模块")
    except ImportError as e:
        logger.error(f"❌ 导入app模块失败: {str(e)}")
        import traceback
        traceback.print_exc()
        return
    
    # 在单独线程中运行服务器
    with ThreadPoolExecutor(max_workers=1) as executor:
        server_future = executor.submit(run_server)
        
        try:
            # 测试API端点
            await test_endpoints()
            
        except Exception as e:
            logger.error(f"测试过程中发生异常: {str(e)}")
            import traceback
            traceback.print_exc()
        finally:
            # 停止服务器（在实际环境中可能需要更优雅的关闭方式）
            logger.info("尝试停止服务器...")
            if not server_future.done():
                # 注意：这是一个强制终止的简单方式，在实际生产环境中应使用更优雅的关闭机制
                import os
                import signal
                os.kill(os.getpid(), signal.SIGINT)
    
    logger.info("详细测试完成")

if __name__ == "__main__":
    # 运行主函数
    asyncio.run(main())