"""
資料庫連線與基礎設定
使用 SQLite 作為本地端資料庫
"""
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# SQLite 資料庫檔案路徑
DATABASE_URL = "sqlite:///../financial_transaction.db"

# 建立資料庫引擎
engine = create_engine(
    DATABASE_URL, 
    connect_args={"check_same_thread": False}  # SQLite 需要此設定
)

# 建立 Session 工廠
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 宣告基礎類別
Base = declarative_base()

def get_db():
    """
    取得資料庫 Session
    用於 FastAPI 的依賴注入
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Made with Bob
