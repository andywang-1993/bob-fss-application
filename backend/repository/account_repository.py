"""
帳戶資料存取層
負責與 Account 資料表的互動
注意：此版本刻意保留一些可改善的地方，例如：
- 部分查詢邏輯可以抽象化
- 錯誤處理不夠完整
"""
from sqlalchemy.orm import Session
from models.models import Account

class AccountRepository:
    """
    帳戶資料存取類別
    """
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_account_by_number(self, account_number: str):
        """
        根據帳號查詢帳戶
        """
        # 直接查詢，沒有額外的錯誤處理
        return self.db.query(Account).filter(
            Account.account_number == account_number
        ).first()
    
    def get_account_by_id(self, account_id: int):
        """
        根據 ID 查詢帳戶
        """
        return self.db.query(Account).filter(Account.id == account_id).first()
    
    def update_balance(self, account_id: int, new_balance: float):
        """
        更新帳戶餘額
        注意：此方法直接更新，沒有檢查餘額是否合理
        """
        account = self.get_account_by_id(account_id)
        if account:
            account.balance = new_balance
            self.db.commit()
            self.db.refresh(account)
        return account
    
    def create_account(self, account_number: str, account_name: str, initial_balance: float = 0.0):
        """
        建立新帳戶
        """
        account = Account(
            account_number=account_number,
            account_name=account_name,
            balance=initial_balance
        )
        self.db.add(account)
        self.db.commit()
        self.db.refresh(account)
        return account

# Made with Bob
