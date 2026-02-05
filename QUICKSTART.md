# 快速入門指南

## 🚀 三步驟啟動系統

### 方法一：使用啟動腳本（推薦）

#### macOS / Linux
```bash
./start.sh
```

#### Windows
```cmd
start.bat
```

### 方法二：手動啟動

#### 步驟 1：安裝套件
```bash
pip install -r requirements.txt
```

#### 步驟 2：初始化資料庫
```bash
python init_database.py
```

#### 步驟 3：啟動服務
```bash
cd backend && python main.py
```

## 🌐 存取系統

啟動成功後，開啟瀏覽器並前往：

- **前端介面**: http://localhost:8000/static/index.html
- **API 文件**: http://localhost:8000/docs
- **健康檢查**: http://localhost:8000/health

## 📝 測試帳戶

系統已預先建立 5 個測試帳戶：

| 帳號 | 戶名 | 初始餘額 |
|------|------|----------|
| ACC001 | 張三 | 10,000 元 |
| ACC002 | 李四 | 5,000 元 |
| ACC003 | 王五 | 15,000 元 |
| ACC004 | 趙六 | 3,000 元 |
| ACC005 | 錢七 | 20,000 元 |

## 🎯 快速測試

### 測試 1：查詢帳戶
1. 在「帳戶查詢」區塊輸入：`ACC001`
2. 點擊「查詢帳戶」
3. 查看帳戶資訊

### 測試 2：扣款交易（成功）
1. 交易類型：選擇「扣款 (DEBIT)」
2. 帳號：`ACC001`
3. 金額：`1000`
4. 說明：`購物消費`
5. 點擊「送出交易」
6. 查看交易結果

### 測試 3：扣款交易（餘額不足）
1. 交易類型：選擇「扣款 (DEBIT)」
2. 帳號：`ACC004`（餘額只有 3,000）
3. 金額：`5000`
4. 點擊「送出交易」
5. 系統會顯示「餘額不足」錯誤

### 測試 4：入帳交易
1. 交易類型：選擇「入帳 (CREDIT)」
2. 帳號：`ACC002`
3. 金額：`3000`
4. 說明：`薪資入帳`
5. 點擊「送出交易」
6. 查看交易結果

## 🔧 使用 API 測試

### 使用 curl 測試

#### 查詢帳戶
```bash
curl http://localhost:8000/api/transactions/account/ACC001
```

#### 扣款交易
```bash
curl -X POST http://localhost:8000/api/transactions/debit \
  -H "Content-Type: application/json" \
  -d '{
    "account_number": "ACC001",
    "amount": 1000.00,
    "description": "購物消費"
  }'
```

#### 入帳交易
```bash
curl -X POST http://localhost:8000/api/transactions/credit \
  -H "Content-Type: application/json" \
  -d '{
    "account_number": "ACC001",
    "amount": 5000.00,
    "description": "薪資入帳"
  }'
```

### 使用 Swagger UI 測試

1. 開啟 http://localhost:8000/docs
2. 展開任一 API 端點
3. 點擊「Try it out」
4. 填入參數
5. 點擊「Execute」
6. 查看回應結果

## 📊 查看資料庫

### 使用 SQLite 工具

推薦使用以下工具查看資料庫內容：

- **DB Browser for SQLite**: https://sqlitebrowser.org/
- **DBeaver**: https://dbeaver.io/
- **VS Code SQLite 擴充套件**

資料庫檔案位置：`financial_transaction.db`

### 使用 Python 查詢

```python
import sqlite3

conn = sqlite3.connect('financial_transaction.db')
cursor = conn.cursor()

# 查詢所有帳戶
cursor.execute("SELECT * FROM accounts")
print(cursor.fetchall())

# 查詢所有交易
cursor.execute("SELECT * FROM transactions")
print(cursor.fetchall())

conn.close()
```

## ❓ 常見問題

### Q1: 啟動時出現 "Module not found" 錯誤
**A**: 請確認已安裝所有套件：
```bash
pip install -r requirements.txt
```

### Q2: 前端無法連接後端
**A**: 請確認：
1. 後端服務是否正常啟動（檢查終端機輸出）
2. 瀏覽器是否開啟 http://localhost:8000/static/index.html
3. 檢查瀏覽器開發者工具的 Console 是否有錯誤訊息

### Q3: 資料庫檔案在哪裡？
**A**: 資料庫檔案 `financial_transaction.db` 位於專案根目錄

### Q4: 如何重置資料庫？
**A**: 刪除 `financial_transaction.db` 檔案，然後重新執行：
```bash
python init_database.py
```

### Q5: 如何停止服務？
**A**: 在終端機按 `Ctrl + C`

## 🎓 下一步

完成快速測試後，您可以：

1. 閱讀 [README.md](README.md) 了解完整功能
2. 查看 [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md) 了解專案架構
3. 使用 GenAI 工具分析與優化程式碼
4. 擴充新功能（如：轉帳、交易查詢、帳戶管理等）

## 💡 提示

- 每次交易都會產生唯一的交易編號
- 失敗的交易也會被記錄在資料庫中
- 可以透過 API 文件 (http://localhost:8000/docs) 查看所有可用端點
- 前端介面會即時顯示交易結果與帳戶餘額

---

**祝您使用愉快！如有問題，請參考 README.md 或查看程式碼註解。**