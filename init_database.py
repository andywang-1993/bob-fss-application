"""
資料庫初始化腳本
建立資料表並插入測試資料
"""
from backend.models import Base, engine, SessionLocal, Account

def init_database():
    """
    初始化資料庫
    1. 建立所有資料表
    2. 插入測試帳戶資料
    """
    print("開始初始化資料庫...")
    
    # 建立所有資料表
    Base.metadata.create_all(bind=engine)
    print("✓ 資料表建立完成")
    
    # 建立 Session
    db = SessionLocal()
    
    try:
        # 檢查是否已有資料
        existing_accounts = db.query(Account).count()
        
        if existing_accounts > 0:
            print(f"資料庫已有 {existing_accounts} 個帳戶，跳過測試資料建立")
            return
        
        # 建立測試帳戶
        test_accounts = [
            Account(
                account_number="ACC001",
                account_name="張三",
                balance=10000.00
            ),
            Account(
                account_number="ACC002",
                account_name="李四",
                balance=5000.00
            ),
            Account(
                account_number="ACC003",
                account_name="王五",
                balance=15000.00
            ),
            Account(
                account_number="ACC004",
                account_name="趙六",
                balance=3000.00
            ),
            Account(
                account_number="ACC005",
                account_name="錢七",
                balance=20000.00
            )
        ]
        
        # 批次插入
        db.add_all(test_accounts)
        db.commit()
        
        print(f"✓ 成功建立 {len(test_accounts)} 個測試帳戶")
        print("\n測試帳戶列表：")
        print("-" * 50)
        for account in test_accounts:
            print(f"帳號: {account.account_number} | 戶名: {account.account_name} | 餘額: {account.balance:,.2f} 元")
        print("-" * 50)
        
    except Exception as e:
        print(f"✗ 初始化失敗: {str(e)}")
        db.rollback()
    finally:
        db.close()
    
    print("\n資料庫初始化完成！")

if __name__ == "__main__":
    init_database()

# Made with Bob
