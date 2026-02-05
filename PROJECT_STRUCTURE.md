# 專案結構說明

```
bob-fss/
│
├── backend/                          # 後端程式碼
│   ├── __init__.py
│   ├── main.py                       # FastAPI 應用程式入口
│   │
│   ├── api/                          # API Layer（RESTful 端點）
│   │   ├── __init__.py
│   │   └── transaction_api.py        # 交易相關 API 路由
│   │
│   ├── service/                      # Service Layer（商業邏輯）
│   │   ├── __init__.py
│   │   └── transaction_service.py    # 交易處理服務
│   │
│   ├── repository/                   # Repository Layer（資料存取）
│   │   ├── __init__.py
│   │   ├── account_repository.py     # 帳戶資料存取
│   │   └── transaction_repository.py # 交易紀錄資料存取
│   │
│   └── models/                       # 資料模型
│       ├── __init__.py
│       ├── database.py               # 資料庫連線設定
│       └── models.py                 # SQLAlchemy ORM 模型
│
├── frontend/                         # 前端程式碼
│   ├── index.html                    # 使用者介面
│   └── app.js                        # 前端邏輯與 API 呼叫
│
├── static/                           # 靜態檔案目錄（空）
│
├── init_database.py                  # 資料庫初始化腳本
├── requirements.txt                  # Python 套件依賴
├── README.md                         # 專案說明文件
├── PROJECT_STRUCTURE.md              # 本檔案
├── .gitignore                        # Git 忽略檔案設定
│
└── financial_transaction.db          # SQLite 資料庫（執行後產生）
```

## 檔案說明

### 後端核心檔案

| 檔案 | 說明 | 主要功能 |
|------|------|----------|
| `backend/main.py` | FastAPI 主程式 | 啟動服務、註冊路由、CORS 設定 |
| `backend/api/transaction_api.py` | 交易 API | 提供扣款、入帳、查詢等端點 |
| `backend/service/transaction_service.py` | 交易服務 | 處理交易商業邏輯、驗證、錯誤處理 |
| `backend/repository/account_repository.py` | 帳戶資料存取 | 查詢、更新帳戶資料 |
| `backend/repository/transaction_repository.py` | 交易資料存取 | 建立、查詢交易紀錄 |
| `backend/models/database.py` | 資料庫設定 | SQLAlchemy 引擎、Session 管理 |
| `backend/models/models.py` | 資料模型 | Account、Transaction ORM 模型 |

### 前端檔案

| 檔案 | 說明 | 主要功能 |
|------|------|----------|
| `frontend/index.html` | 使用者介面 | 提供交易操作與查詢介面 |
| `frontend/app.js` | 前端邏輯 | 處理使用者互動、呼叫後端 API |

### 設定與工具檔案

| 檔案 | 說明 |
|------|------|
| `init_database.py` | 初始化資料庫並建立測試帳戶 |
| `requirements.txt` | Python 套件依賴清單 |
| `README.md` | 完整的專案說明與使用指南 |
| `.gitignore` | Git 版本控制忽略設定 |

## 資料流向

```
使用者操作
    ↓
frontend/index.html (UI)
    ↓
frontend/app.js (發送 HTTP 請求)
    ↓
backend/api/transaction_api.py (接收請求)
    ↓
backend/service/transaction_service.py (商業邏輯處理)
    ↓
backend/repository/*.py (資料存取)
    ↓
backend/models/models.py (ORM 模型)
    ↓
SQLite 資料庫 (financial_transaction.db)
```

## 三層式架構說明

### 1. API Layer（API 層）
- **職責**: 接收 HTTP 請求、驗證輸入、回傳回應
- **檔案**: `backend/api/transaction_api.py`
- **特點**: 使用 FastAPI 的路由裝飾器、Pydantic 模型驗證

### 2. Service Layer（服務層）
- **職責**: 實作商業邏輯、協調多個 Repository、處理交易流程
- **檔案**: `backend/service/transaction_service.py`
- **特點**: 包含帳戶驗證、餘額檢查、交易處理等邏輯

### 3. Repository Layer（資料存取層）
- **職責**: 與資料庫互動、執行 CRUD 操作
- **檔案**: `backend/repository/*.py`
- **特點**: 使用 SQLAlchemy ORM、封裝資料庫操作

## 刻意保留的改善空間

此專案**刻意保留**以下可改善的地方，以展示 GenAI 的優化價值：

1. ✅ **程式碼重複**: Service 層有重複的帳戶查詢邏輯
2. ✅ **錯誤處理**: 缺少完整的例外處理機制
3. ✅ **耦合度**: Service 與 Repository 耦合度較高
4. ✅ **並發控制**: 沒有處理多筆交易同時操作的情況
5. ✅ **驗證邏輯**: 可以加強輸入驗證與業務規則檢查
6. ✅ **日誌系統**: 缺少完整的操作日誌
7. ✅ **測試覆蓋**: 沒有單元測試與整合測試

這些都是實際企業專案中常見的技術債，非常適合用來展示 GenAI 如何協助改善既有程式碼。