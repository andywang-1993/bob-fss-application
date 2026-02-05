"""
資料庫模型定義
包含：
1. Account（帳戶表）
2. Transaction（交易紀錄表）
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base

class Account(Base):
    """
    帳戶資料表
    儲存客戶帳戶基本資訊與餘額
    """
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    account_number = Column(String(20), unique=True, index=True, nullable=False)
    account_name = Column(String(100), nullable=False)
    balance = Column(Float, default=0.0, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

class Transaction(Base):
    """
    交易紀錄表
    儲存所有交易的歷史紀錄
    """
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    transaction_id = Column(String(50), unique=True, index=True, nullable=False)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    transaction_type = Column(String(20), nullable=False)  # DEBIT, CREDIT
    amount = Column(Float, nullable=False)
    balance_before = Column(Float, nullable=False)
    balance_after = Column(Float, nullable=False)
    status = Column(String(20), nullable=False)  # SUCCESS, FAILED
    description = Column(String(200))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

# Made with Bob
