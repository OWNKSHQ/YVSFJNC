# KIOS 項目 Windows 遷移適配指南

本指南旨在幫助用戶將 KIOS 項目從 Linux 環境遷移到 Windows 10/11 環境，並保持與本地 Ollama 模型的兼容性。

## 1. 環境準備

### 1.1 Python 安裝
- 建議使用 **Python 3.10 或 3.11**。
- **注意**：安裝時務必勾選 "Add Python to PATH"。

### 1.2 編譯工具 (Visual Studio Build Tools)
由於 `roboticstoolbox-python` 和 `spatialmath-python` 包含 C++ 擴展，Windows 下需要安裝編譯器：
1. 下載 [Visual Studio Build Tools](https://visualstudio.microsoft.com/visual-cpp-build-tools/)。
2. 在安裝程序中選擇「使用 C++ 的桌面開發」(Desktop development with C++)。

### 1.3 Graphviz 安裝
KIOS 使用 Graphviz 可視化行為樹：
1. 下載 Windows 安裝包：[Graphviz Downloads](https://graphviz.org/download/)。
2. 安裝後，手動將 `bin` 目錄（如 `C:\Program Files\Graphviz\bin`）添加到系統環境變量 **PATH** 中。

---

## 2. 項目配置與依賴安裝

### 2.1 創建虛擬環境
建議在項目根目錄下創建虛擬環境以避免依賴衝突：
```powershell
python -m venv venv
.\venv\Scripts\activate
```

### 2.2 安裝依賴
Windows 下安裝依賴時，建議先更新 `pip` 和 `setuptools`：
```powershell
pip install --upgrade pip setuptools wheel
pip install -r requirements.txt
```

**常見問題處理**：
- 如果 `roboticstoolbox-python` 安裝失敗，請確保 VS Build Tools 已正確安裝。
- 如果遇到 `spatialmath` 相關錯誤，請嘗試單獨安裝：`pip install spatialmath-python`。

---

## 3. 代碼適配 (Windows 特有)

### 3.1 路徑處理
Windows 使用反斜槓 `\`，而 Linux 使用 `/`。雖然 Python 的 `os.path.join` 可以處理，但硬編碼的路徑需要修改。

**關鍵修改點**：
在 `kios_agent/kios_graph.py` 中，我們已經引入了 `getpass` 來處理用戶名獲取問題，這在 Windows 下同樣有效。

### 3.2 環境變量 (.env)
在 Windows 下，`.env` 文件路徑保持不變，但內容需注意路徑轉義：
```env
KIOS_DATA_DIR=C:\Users\{username}\kios_data
OLLAMA_MODEL=llama3.2:1b
OLLAMA_BASE_URL=http://localhost:11434/v1
OLLAMA_API_KEY=ollama
```

---

## 4. 運行本地模型 (Ollama for Windows)

1. 前往 [Ollama 官網](https://ollama.com/download/windows) 下載並安裝 Windows 版。
2. 打開 PowerShell，下載模型：
   ```powershell
   ollama run llama3.2:1b
   ```
3. 確保 Ollama 服務正在運行（通常在系統托盤中）。

---

## 5. 驗證運行

使用 PowerShell 運行測試腳本：
```powershell
python verify_kios_generation.py
```

---

## 總結
遷移至 Windows 的核心在於 **C++ 編譯環境** 和 **Graphviz 路徑配置**。完成這些步驟後，KIOS 即可在 Windows 上完美運行。
