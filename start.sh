#!/bin/bash

# 金融交易模擬系統 - 快速啟動腳本

echo "=================================="
echo "金融交易模擬系統 - 啟動中..."
echo "=================================="
echo ""

# 檢查 Python 是否安裝
if ! command -v python3 &> /dev/null
then
    echo "❌ 錯誤: 找不到 Python3，請先安裝 Python 3.8 或以上版本"
    exit 1
fi

echo "✓ Python 版本:"
python3 --version
echo ""

# 檢查是否已安裝套件
if ! python3 -c "import fastapi" &> /dev/null
then
    echo "📦 偵測到尚未安裝套件，開始安裝..."
    pip3 install -r requirements.txt
    echo ""
fi

# 檢查資料庫是否存在
if [ ! -f "financial_transaction.db" ]; then
    echo "🗄️  初始化資料庫..."
    python3 init_database.py
    echo ""
fi

# 啟動服務
echo "🚀 啟動 FastAPI 服務..."
echo ""
echo "服務位址:"
echo "  - 前端介面: http://localhost:8000/static/index.html"
echo "  - API 文件: http://localhost:8000/docs"
echo "  - 健康檢查: http://localhost:8000/health"
echo ""
echo "按 Ctrl+C 停止服務"
echo "=================================="
echo ""

cd backend && python3 main.py

# Made with Bob
