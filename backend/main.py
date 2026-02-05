"""
FastAPI 主應用程式
啟動後端服務的入口點
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from api import transaction_router
from models import Base, engine

# 建立資料表（如果不存在）
Base.metadata.create_all(bind=engine)

# 建立 FastAPI 應用程式
app = FastAPI(
    title="金融交易模擬系統",
    description="企業級金融交易處理系統 - 用於展示 GenAI 在程式碼理解與優化上的價值",
    version="1.0.0"
)

# CORS 設定（允許前端跨域請求）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 實務上應該限制特定來源
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 掛載靜態檔案（前端）
app.mount("/static", StaticFiles(directory="../frontend"), name="static")

# 註冊 API 路由
app.include_router(transaction_router)

@app.get("/")
def read_root():
    """
    根路徑
    """
    return {
        "message": "金融交易模擬系統 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    """
    健康檢查端點
    """
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    # 啟動服務
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True  # 開發模式，程式碼變更時自動重載
    )

# Made with Bob
