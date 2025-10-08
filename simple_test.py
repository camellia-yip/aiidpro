# 简单的测试脚本，只检查app.py是否能正确导入和初始化
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

print("=== 测试app.py导入和初始化 ===")

try:
    # 尝试导入app模块
    from app import app
    print("✅ 成功导入app模块")
    
    # 尝试获取应用路由信息
    routes = app.routes
    print(f"✅ 成功获取路由信息，共有 {len(routes)} 条路由")
    
    # 打印路由信息，看看有哪些端点可用
    print("\n已注册的路由:")
    for route in routes:
        if hasattr(route, "path") and hasattr(route, "methods"):
            print(f"- {route.path} [{', '.join(route.methods)}]")
            
except Exception as e:
    print(f"❌ 导入或初始化失败: {str(e)}")
    import traceback
    traceback.print_exc()
    
print("\n=== 测试完成 ===")