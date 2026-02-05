@echo off
chcp 65001 >nul
echo ==================================
echo 金融交易模擬系統 - 啟動中...
echo ==================================
echo.

REM 檢查 Python 是否安裝
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 錯誤: 找不到 Python，請先安裝 Python 3.8 或以上版本
    pause
    exit /b 1
)

echo ✓ Python 版本:
python --version
echo.

REM 檢查是否已安裝套件
python -c "import fastapi" >nul 2>&1
if errorlevel 1 (
    echo 📦 偵測到尚未安裝套件，開始安裝...
    pip install -r requirements.txt
    echo.
)

REM 檢查資料庫是否存在
if not exist "financial_transaction.db" (
    echo 🗄️  初始化資料庫...
    python init_database.py
    echo.
)

REM 啟動服務
echo 🚀 啟動 FastAPI 服務...
echo.
echo 服務位址:
echo   - 前端介面: http://localhost:8000/static/index.html
echo   - API 文件: http://localhost:8000/docs
echo   - 健康檢查: http://localhost:8000/health
echo.
echo 按 Ctrl+C 停止服務
echo ==================================
echo.

cd backend && python main.py

@REM Made with Bob
