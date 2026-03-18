# KIOS - Windows & Local LLM Adaptation

本項目是 [ProNeverFake/kios](https://github.com/proneverfake/kios) 的 Windows 兼容與本地模型適配版本。

## 主要改進 (Features)

1.  **Windows 環境兼容**：修復了路徑處理與 `os.getlogin()` 在 Windows 下的兼容性問題。
2.  **本地模型適配 (Ollama)**：支持通過 OpenAI 兼容接口對接到本地運行的 Ollama 模型（如 Llama 3.2），實現零成本、隱私安全的任務規劃。
3.  **環境變量驅動**：支持通過 `.env` 文件靈活切換 LLM 供應商與模型。

## 快速開始 (Quick Start)

### 1. 環境配置
請參考 [WINDOWS_GUIDE.md](./WINDOWS_GUIDE.md) 了解詳細的 Windows 環境安裝步驟（包括 Python, VS Build Tools, Graphviz 等）。

### 2. 本地模型設置
請參考 [FREE_LLM_ADAPTATION.md](./FREE_LLM_ADAPTATION.md) 了解如何配置 Ollama 與 KIOS 的對接。

### 3. 安裝依賴
```powershell
pip install -r requirements.txt
pip install -e ./kios_bt_planning
```

### 4. 運行驗證
```powershell
python verify_windows.py
```

## 項目文件說明
- `WINDOWS_GUIDE.md`: Windows 遷移與配置詳細指南。
- `FREE_LLM_ADAPTATION.md`: 本地 LLM (Ollama) 適配報告。
- `verify_windows.py`: 針對 Windows 與本地模型優化的驗證腳本。
- `.env.example`: 環境變量配置模板。

## 鳴謝
感謝原作者 [ProNeverFake](https://github.com/proneverfake) 提供的開源 KIOS 項目。
