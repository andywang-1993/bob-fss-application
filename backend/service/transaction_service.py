"""
交易服務層
負責處理交易相關的商業邏輯
注意：此版本刻意保留一些可改善的地方：
1. 部分邏輯重複（例如餘額檢查）
2. 錯誤處理不夠完整
3. 與 Repository 層的耦合度較高
4. 缺少交易鎖定機制（實務上需要處理並發問題）
"""
from sqlalchemy.orm import Session
from repository.account_repository import AccountRepository
from repository.transaction_repository import TransactionRepository

class TransactionService:
    """
    交易服務類別
    """
    
    def __init__(self, db: Session):
        self.db = db
        self.account_repo = AccountRepository(db)
        self.transaction_repo = TransactionRepository(db)
    
    def process_debit_transaction(self, account_number: str, amount: float, description: str = "扣款交易"):
        """
        處理扣款交易
        流程：
        1. 驗證帳戶是否存在
        2. 檢查餘額是否足夠
        3. 執行扣款
        4. 記錄交易
        
        注意：此方法缺少完整的錯誤處理與交易回滾機制
        """
        # 步驟 1: 查詢帳戶
        account = self.account_repo.get_account_by_number(account_number)
        
        if not account:
            # 簡單的錯誤處理，實務上應該有更完整的例外處理
            return {
                "success": False,
                "message": "帳戶不存在",
                "transaction_id": None
            }
        
        # 步驟 2: 檢查餘額（邏輯重複，可以抽取）
        if account.balance < amount:
            # 記錄失敗的交易
            transaction = self.transaction_repo.create_transaction(
                account_id=account.id,
                transaction_type="DEBIT",
                amount=amount,
                balance_before=account.balance,
                balance_after=account.balance,
                status="FAILED",
                description=f"{description} - 餘額不足"
            )
            
            return {
                "success": False,
                "message": "餘額不足",
                "transaction_id": transaction.transaction_id,
                "balance": account.balance
            }
        
        # 步驟 3: 執行扣款
        balance_before = account.balance
        balance_after = account.balance - amount
        
        # 更新餘額（直接呼叫 repository，沒有額外的驗證）
        self.account_repo.update_balance(account.id, balance_after)
        
        # 步驟 4: 記錄成功的交易
        transaction = self.transaction_repo.create_transaction(
            account_id=account.id,
            transaction_type="DEBIT",
            amount=amount,
            balance_before=balance_before,
            balance_after=balance_after,
            status="SUCCESS",
            description=description
        )
        
        return {
            "success": True,
            "message": "交易成功",
            "transaction_id": transaction.transaction_id,
            "balance": balance_after,
            "amount": amount
        }
    
    def process_credit_transaction(self, account_number: str, amount: float, description: str = "入帳交易"):
        """
        處理入帳交易
        注意：此方法與 process_debit_transaction 有部分重複邏輯
        """
        # 查詢帳戶（重複邏輯）
        account = self.account_repo.get_account_by_number(account_number)
        
        if not account:
            return {
                "success": False,
                "message": "帳戶不存在",
                "transaction_id": None
            }
        
        # 執行入帳
        balance_before = account.balance
        balance_after = account.balance + amount
        
        self.account_repo.update_balance(account.id, balance_after)
        
        # 記錄交易
        transaction = self.transaction_repo.create_transaction(
            account_id=account.id,
            transaction_type="CREDIT",
            amount=amount,
            balance_before=balance_before,
            balance_after=balance_after,
            status="SUCCESS",
            description=description
        )
        
        return {
            "success": True,
            "message": "交易成功",
            "transaction_id": transaction.transaction_id,
            "balance": balance_after,
            "amount": amount
        }
    
    def get_account_info(self, account_number: str):
        """
        查詢帳戶資訊
        """
        account = self.account_repo.get_account_by_number(account_number)
        
        if not account:
            return None
        
        return {
            "account_number": account.account_number,
            "account_name": account.account_name,
            "balance": account.balance
        }

# Made with Bob
