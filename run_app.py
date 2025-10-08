# 通过Python代码直接运行FastAPI应用
import uvicorn
import sys
import os
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, 
                   format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

if __name__ == "__main__":
    logger.info("尝试直接运行FastAPI应用...")
    
    try:
        # 直接运行uvicorn，不使用reload模式，这样更容易看到错误信息
        uvicorn.run(
            "app:app", 
            host="127.0.0.1", 
            port=8000, 
            reload=False,  # 禁用reload模式
            log_level="debug"  # 设置详细的日志级别
        )
        
    except Exception as e:
        logger.error(f"运行应用时发生错误: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)