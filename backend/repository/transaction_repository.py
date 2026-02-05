"""
交易紀錄資料存取層
負責與 Transaction 資料表的互動
"""
from sqlalchemy.orm import Session
from models.models import Transaction
from datetime import datetime
import uuid

class TransactionRepository:
    """
    交易紀錄資料存取類別
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def create_transaction(
        self, 
        account_id: int, 
        transaction_type: str,
        amount: float,
        balance_before: float,
        balance_after: float,
        status: str,
        description: str = None
    ):
        """
        建立交易紀錄
        注意：transaction_id 的生成方式較簡單，實務上可能需要更複雜的編號規則
        """
        transaction_id = f"TXN{datetime.now().strftime('%Y%m%d%H%M%S')}{str(uuid.uuid4())[:8]}"
        
        transaction = Transaction(
            transaction_id=transaction_id,
            account_id=account_id,
            transaction_type=transaction_type,
            amount=amount,
            balance_before=balance_before,
            balance_after=balance_after,
            status=status,
            description=description
        )
        
        self.db.add(transaction)
        self.db.commit()
        self.db.refresh(transaction)
        return transaction
    
    def get_transaction_by_id(self, transaction_id: str):
        """
        根據交易編號查詢交易
        """
        return self.db.query(Transaction).filter(
            Transaction.transaction_id == transaction_id
        ).first()
    
    def get_transactions_by_account(self, account_id: int, limit: int = 10):
        """
        查詢帳戶的交易紀錄
        """
        return self.db.query(Transaction).filter(
            Transaction.account_id == account_id
        ).order_by(Transaction.created_at.desc()).limit(limit).all()

# Made with Bob
