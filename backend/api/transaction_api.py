"""
交易 API 路由
提供 RESTful API 端點供前端呼叫
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from models.database import get_db
from service.transaction_service import TransactionService

router = APIRouter(prefix="/api/transactions", tags=["transactions"])

# Request Models
class DebitTransactionRequest(BaseModel):
    """扣款交易請求"""
    account_number: str
    amount: float
    description: str = "扣款交易"

class CreditTransactionRequest(BaseModel):
    """入帳交易請求"""
    account_number: str
    amount: float
    description: str = "入帳交易"

# Response Models
class TransactionResponse(BaseModel):
    """交易回應"""
    success: bool
    message: str
    transaction_id: str = None
    balance: float = None
    amount: float = None

@router.post("/debit", response_model=TransactionResponse)
def create_debit_transaction(
    request: DebitTransactionRequest,
    db: Session = Depends(get_db)
):
    """
    扣款交易 API
    
    處理流程：
    1. 接收前端請求
    2. 呼叫 Service Layer 處理商業邏輯
    3. 回傳結果
    
    注意：此版本的錯誤處理較簡單，實務上需要更完整的例外處理
    """
    service = TransactionService(db)
    
    # 基本驗證（可以更完整）
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="交易金額必須大於 0")
    
    result = service.process_debit_transaction(
        account_number=request.account_number,
        amount=request.amount,
        description=request.description
    )
    
    # 簡單的錯誤處理
    if not result["success"]:
        return TransactionResponse(**result)
    
    return TransactionResponse(**result)

@router.post("/credit", response_model=TransactionResponse)
def create_credit_transaction(
    request: CreditTransactionRequest,
    db: Session = Depends(get_db)
):
    """
    入帳交易 API
    """
    service = TransactionService(db)
    
    if request.amount <= 0:
        raise HTTPException(status_code=400, detail="交易金額必須大於 0")
    
    result = service.process_credit_transaction(
        account_number=request.account_number,
        amount=request.amount,
        description=request.description
    )
    
    if not result["success"]:
        return TransactionResponse(**result)
    
    return TransactionResponse(**result)

@router.get("/account/{account_number}")
def get_account_info(
    account_number: str,
    db: Session = Depends(get_db)
):
    """
    查詢帳戶資訊 API
    """
    service = TransactionService(db)
    account_info = service.get_account_info(account_number)
    
    if not account_info:
        raise HTTPException(status_code=404, detail="帳戶不存在")
    
    return account_info

# Made with Bob
