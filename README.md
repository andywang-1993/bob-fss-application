# 金融交易模擬系統

## 📋 專案概述

這是一個**符合企業實務情境**的金融交易模擬應用程式，用於展示生成式 AI 在「既有程式碼理解、改寫、優化與延伸」上的價值。

此系統模擬銀行或金融機構內部的交易處理流程，包含：
- 交易請求處理
- 帳戶驗證
- 餘額檢查
- 扣款/入帳操作
- 交易紀錄管理

## 🏗️ 系統架構

### 後端架構（Python + FastAPI）

```
backend/
├── api/                    # API Layer（RESTful 端點）
│   ├── __init__.py
│   └── transaction_api.py
├── service/                # Service Layer（商業邏輯）
│   ├── __init__.py
│   └── transaction_service.py
├── repository/             # Repository Layer（資料存取）
│   ├── __init__.py
│   ├── account_repository.py
│   └── transaction_repository.py
├── models/                 # 資料模型
│   ├── __init__.py
│   ├── database.py        # 資料庫連線設定
│   └── models.py          # SQLAlchemy ORM 模型
├── __init__.py
└── main.py                # FastAPI 應用程式入口
```

### 前端架構（HTML + JavaScript）

```
frontend/
├── index.html             # 使用者介面
└── app.js                 # 前端邏輯與 API 呼叫
```

### 資料庫架構（SQLite + SQLAlchemy）

**accounts 資料表（帳戶表）**
- id: 主鍵
- account_number: 帳號（唯一）
- account_name: 戶名
- balance: 餘額
- created_at: 建立時間
- updated_at: 更新時間

**transactions 資料表（交易紀錄表）**
- id: 主鍵
- transaction_id: 交易編號（唯一）
- account_id: 帳戶 ID（外鍵）
- transaction_type: 交易類型（DEBIT/CREDIT）
- amount: 交易金額
- balance_before: 交易前餘額
- balance_after: 交易後餘額
- status: 交易狀態（SUCCESS/FAILED）
- description: 交易說明
- created_at: 交易時間

## 🚀 快速開始

### 環境需求

- Python 3.8+
- pip

### 安裝步驟

1. **安裝 Python 套件**

```bash
pip install -r requirements.txt
```

2. **初始化資料庫**

```bash
python init_database.py
```

此腳本會：
- 建立 SQLite 資料庫檔案（`financial_transaction.db`）
- 建立資料表結構
- 插入 5 個測試帳戶

測試帳戶列表：
- ACC001 - 張三 - 餘額: 10,000 元
- ACC002 - 李四 - 餘額: 5,000 元
- ACC003 - 王五 - 餘額: 15,000 元
- ACC004 - 趙六 - 餘額: 3,000 元
- ACC005 - 錢七 - 餘額: 20,000 元

3. **啟動後端服務**

```bash
cd backend && python main.py
```

或使用 uvicorn（從 backend 目錄）：

```bash
cd backend && uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

服務啟動後：
- API 文件：http://localhost:8000/docs
- 健康檢查：http://localhost:8000/health

4. **開啟前端介面**

在瀏覽器中開啟：
```
http://localhost:8000/static/index.html
```

## 📡 API 端點

### 1. 查詢帳戶資訊

```http
GET /api/transactions/account/{account_number}
```

**回應範例：**
```json
{
  "account_number": "ACC001",
  "account_name": "張三",
  "balance": 10000.00
}
```

### 2. 扣款交易

```http
POST /api/transactions/debit
Content-Type: application/json

{
  "account_number": "ACC001",
  "amount": 1000.00,
  "description": "購物消費"
}
```

**回應範例：**
```json
{
  "success": true,
  "message": "交易成功",
  "transaction_id": "TXN20260205123456abcd1234",
  "balance": 9000.00,
  "amount": 1000.00
}
```

### 3. 入帳交易

```http
POST /api/transactions/credit
Content-Type: application/json

{
  "account_number": "ACC001",
  "amount": 5000.00,
  "description": "薪資入帳"
}
```

## 🎯 使用範例

### 範例 1：查詢帳戶

1. 在前端介面的「帳戶查詢」區塊
2. 輸入帳號：`ACC001`
3. 點擊「查詢帳戶」按鈕
4. 系統顯示帳戶資訊

### 範例 2：扣款交易

1. 在「交易處理」區塊
2. 選擇交易類型：`扣款 (DEBIT)`
3. 輸入帳號：`ACC001`
4. 輸入金額：`1000`
5. 輸入說明：`購物消費`（選填）
6. 點擊「送出交易」
7. 系統顯示交易結果

### 範例 3：餘額不足的情況

1. 嘗試扣款金額大於帳戶餘額
2. 系統會回傳失敗訊息
3. 交易紀錄仍會被記錄（狀態為 FAILED）

## 🔍 刻意保留的改善空間

為了展示 GenAI 的價值，此版本**刻意保留**以下可改善的地方：

### 1. 程式碼重複
- `TransactionService` 中的 `process_debit_transaction` 和 `process_credit_transaction` 有重複的帳戶查詢邏輯
- 可以抽取共用方法

### 2. 錯誤處理不完整
- 缺少完整的例外處理機制
- 沒有統一的錯誤回應格式
- 缺少詳細的錯誤日誌

### 3. 耦合度偏高
- Service Layer 直接依賴 Repository 的具體實作
- 可以引入介面（Interface）或抽象類別

### 4. 缺少並發控制
- 沒有處理多個交易同時操作同一帳戶的情況
- 實務上需要資料庫鎖定機制

### 5. 驗證邏輯可加強
- 帳號格式驗證
- 金額範圍限制
- 交易頻率限制

### 6. 缺少日誌系統
- 沒有完整的操作日誌
- 無法追蹤系統行為

### 7. 測試覆蓋率
- 缺少單元測試
- 缺少整合測試

## 💡 GenAI 優化建議方向

使用生成式 AI 可以協助：

1. **程式碼重構**
   - 識別重複邏輯並抽取共用方法
   - 改善命名與程式結構

2. **錯誤處理強化**
   - 加入完整的 try-catch 機制
   - 建立統一的錯誤處理中介層

3. **架構優化**
   - 引入依賴注入（Dependency Injection）
   - 實作 Repository Pattern 的介面

4. **功能擴充**
   - 加入交易查詢功能
   - 實作帳戶轉帳功能
   - 加入交易限額檢查

5. **效能優化**
   - 加入資料庫連線池
   - 實作快取機制
   - 優化查詢效能

6. **安全性提升**
   - 加入 API 認證機制
   - 實作資料加密
   - 防止 SQL Injection

## 📝 開發注意事項

### 資料庫檔案
- SQLite 資料庫檔案：`financial_transaction.db`
- 位於專案根目錄
- 可以使用 DB Browser for SQLite 等工具查看

### 開發模式
- FastAPI 的 `reload=True` 會在程式碼變更時自動重載
- 適合開發階段使用

### 生產環境建議
- 使用 PostgreSQL 或 MySQL 取代 SQLite
- 加入環境變數管理（如 python-dotenv）
- 使用 Gunicorn 或其他 WSGI 伺服器
- 加入 HTTPS 支援
- 實作完整的日誌系統

## 🛠️ 技術棧

- **後端框架**: FastAPI 0.104.1
- **Web 伺服器**: Uvicorn 0.24.0
- **ORM**: SQLAlchemy 2.0.23
- **資料庫**: SQLite（本地端）
- **前端**: 純 HTML + JavaScript（無框架）
- **API 文件**: Swagger UI（FastAPI 內建）

## 📚 相關資源

- [FastAPI 官方文件](https://fastapi.tiangolo.com/)
- [SQLAlchemy 官方文件](https://docs.sqlalchemy.org/)
- [Pydantic 官方文件](https://docs.pydantic.dev/)

## 📄 授權

此專案僅供學習與展示用途。

---

**專案目的**: 展示生成式 AI 在企業既有程式碼理解、改寫、優化與延伸上的實際應用價值。