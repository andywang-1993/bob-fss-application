/**
 * 金融交易系統前端 JavaScript
 * 負責與後端 API 互動
 */

// API 基礎 URL
const API_BASE_URL = 'http://localhost:8000/api';

/**
 * 查詢帳戶資訊
 */
async function queryAccount() {
    const accountNumber = document.getElementById('queryAccountNumber').value.trim();
    
    if (!accountNumber) {
        alert('請輸入帳號');
        return;
    }

    try {
        const response = await fetch(`${API_BASE_URL}/transactions/account/${accountNumber}`);
        
        if (response.ok) {
            const data = await response.json();
            displayAccountInfo(data);
        } else {
            const error = await response.json();
            alert(error.detail || '查詢失敗');
            hideAccountInfo();
        }
    } catch (error) {
        console.error('查詢錯誤:', error);
        alert('系統錯誤，請稍後再試');
        hideAccountInfo();
    }
}

/**
 * 顯示帳戶資訊
 */
function displayAccountInfo(data) {
    document.getElementById('infoAccountNumber').textContent = data.account_number;
    document.getElementById('infoAccountName').textContent = data.account_name;
    document.getElementById('infoBalance').textContent = data.balance.toFixed(2);
    document.getElementById('accountInfo').style.display = 'block';
}

/**
 * 隱藏帳戶資訊
 */
function hideAccountInfo() {
    document.getElementById('accountInfo').style.display = 'none';
}

/**
 * 處理交易
 */
async function processTransaction() {
    // 取得表單資料
    const transactionType = document.getElementById('transactionType').value;
    const accountNumber = document.getElementById('accountNumber').value.trim();
    const amount = parseFloat(document.getElementById('amount').value);
    const description = document.getElementById('description').value.trim();

    // 驗證輸入
    if (!accountNumber) {
        alert('請輸入帳號');
        return;
    }

    if (!amount || amount <= 0) {
        alert('請輸入有效的交易金額');
        return;
    }

    // 準備請求資料
    const requestData = {
        account_number: accountNumber,
        amount: amount,
        description: description || (transactionType === 'debit' ? '扣款交易' : '入帳交易')
    };

    // 顯示載入中
    showLoading();
    hideResult();

    try {
        // 呼叫 API
        const endpoint = transactionType === 'debit' 
            ? `${API_BASE_URL}/transactions/debit`
            : `${API_BASE_URL}/transactions/credit`;

        const response = await fetch(endpoint, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(requestData)
        });

        const data = await response.json();

        // 隱藏載入中
        hideLoading();

        // 顯示結果
        displayResult(data);

    } catch (error) {
        console.error('交易錯誤:', error);
        hideLoading();
        displayResult({
            success: false,
            message: '系統錯誤，請稍後再試'
        });
    }
}

/**
 * 顯示交易結果
 */
function displayResult(data) {
    const resultBox = document.getElementById('resultBox');
    const resultTitle = document.getElementById('resultTitle');
    const resultMessage = document.getElementById('resultMessage');
    const resultTransactionId = document.getElementById('resultTransactionId');
    const resultBalance = document.getElementById('resultBalance');
    const resultAmount = document.getElementById('resultAmount');

    // 設定樣式
    if (data.success) {
        resultBox.className = 'result-box success';
        resultTitle.textContent = '✅ 交易成功';
    } else {
        resultBox.className = 'result-box error';
        resultTitle.textContent = '❌ 交易失敗';
    }

    // 設定內容
    resultMessage.textContent = `訊息：${data.message}`;
    
    if (data.transaction_id) {
        resultTransactionId.textContent = `交易編號：${data.transaction_id}`;
        resultTransactionId.style.display = 'block';
    } else {
        resultTransactionId.style.display = 'none';
    }

    if (data.balance !== null && data.balance !== undefined) {
        resultBalance.textContent = `帳戶餘額：${data.balance.toFixed(2)} 元`;
        resultBalance.style.display = 'block';
    } else {
        resultBalance.style.display = 'none';
    }

    if (data.amount !== null && data.amount !== undefined) {
        resultAmount.textContent = `交易金額：${data.amount.toFixed(2)} 元`;
        resultAmount.style.display = 'block';
    } else {
        resultAmount.style.display = 'none';
    }

    resultBox.style.display = 'block';
}

/**
 * 顯示載入中
 */
function showLoading() {
    document.getElementById('loading').classList.add('active');
}

/**
 * 隱藏載入中
 */
function hideLoading() {
    document.getElementById('loading').classList.remove('active');
}

/**
 * 隱藏結果
 */
function hideResult() {
    document.getElementById('resultBox').style.display = 'none';
}

/**
 * 清除表單
 */
function clearForm() {
    document.getElementById('accountNumber').value = '';
    document.getElementById('amount').value = '';
    document.getElementById('description').value = '';
    hideResult();
}

/**
 * 頁面載入完成後的初始化
 */
document.addEventListener('DOMContentLoaded', function() {
    console.log('金融交易系統前端已載入');
    
    // 可以在這裡加入其他初始化邏輯
    // 例如：載入預設帳戶列表等
});

// Made with Bob
