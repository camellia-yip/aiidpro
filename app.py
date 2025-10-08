from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import os

# 导入触发服务来管理系统状态
from services.trigger_service import trigger_service

app = FastAPI(title="智能眼镜社交辅助系统", version="1.0")

# 挂载静态文件目录到/ui路径
app.mount("/ui", StaticFiles(directory=".", html=True), name="static")

# 允许跨域请求
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 导入路由
from routes import toggle, recognize, suggest, profile, scene

app.include_router(toggle.router, tags=["触发管理"])
app.include_router(recognize.router, tags=["面部识别"])
app.include_router(suggest.router, tags=["话术生成"])
app.include_router(profile.router, tags=["身份解析"])
app.include_router(scene.router, tags=["场景判断"])

@app.get("/")
def read_root():
    # 直接返回HTML内容
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())