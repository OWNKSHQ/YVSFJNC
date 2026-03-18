# KIOS 項目免費適配方案報告

## 方案概述

本報告詳細介紹了將 **KIOS (Knowledge-based Intelligent Operation System)** 項目從依賴付費 OpenAI API 轉向使用**免費本地模型**的適配過程。我們選擇了 **Ollama** 作為本地 LLM 運行時環境，並成功實現了代碼級別的無縫切換。

### 核心改進

- **運行時環境**：引入 Ollama，支持在本地環境運行開源大模型（如 Llama 3.2）。
- **接口適配**：修改 KIOS 核心代碼，使其支持 OpenAI 兼容的自定義 API 端點。
- **配置優化**：通過環境變量靈活切換模型名稱、API 地址和密鑰。

---

## 環境配置

### 1. 安裝 Ollama

在 Ubuntu 環境下，我們安裝了 Ollama 並配置了適合測試的輕量級模型：

```bash
# 安裝 Ollama
curl -fsSL https://ollama.com/install.sh | sh

# 下載 Llama 3.2 1B 模型 (約 1.3GB)
ollama run llama3.2:1b "Hello"
```

### 2. 環境變量配置

在 `.env` 文件中添加了以下配置，以便 KIOS 自動識別本地模型：

| 變量名 | 數值 | 說明 |
|------|------|------|
| `OLLAMA_MODEL` | `llama3.2:1b` | 指定使用的本地模型名稱 |
| `OLLAMA_BASE_URL` | `http://localhost:11434/v1` | Ollama 的 OpenAI 兼容接口地址 |
| `OLLAMA_API_KEY` | `ollama` | 占位符密鑰，用於繞過 API 檢查 |

---

## 代碼修改細節

我們對 KIOS 的核心組件進行了針對性修改，以支持自定義 LLM 接口。

### 1. `kios_agent/kios_graph.py` 修改

我們將所有硬編碼的 `ChatOpenAI` 初始化修改為從環境變量讀取配置。

**修改示例**：

```python
# 修改前
rec_sk_gen_chain = (
    re_sk_gen_ppt_ppl
    | ChatOpenAI(model="gpt-4-turbo-preview", temperature=0)
    | JsonOutputParser()
)

# 修改後
rec_sk_gen_chain = (
    re_sk_gen_ppt_ppl
    | ChatOpenAI(
        model=os.environ.get("OLLAMA_MODEL", "llama3.2:1b"), 
        temperature=0, 
        base_url=os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1"), 
        api_key=os.environ.get("OLLAMA_API_KEY", "ollama")
    )
    | JsonOutputParser()
)
```

### 2. 兼容性修復

修復了 `os.getlogin()` 在非終端環境（如沙盒或 Docker）下導致的 `OSError`，確保系統在各種環境下都能正確定位數據目錄。

---

## 驗證測試

### 1. 連接性測試 (`test_llm_chain.py`)

驗證了 LangChain 是否能通過 OpenAI 兼容接口成功與 Ollama 通信。
- **結果**：成功。Ollama 響應了 "I'm here and listening. Ollama is ready."

### 2. 行為樹生成測試 (`verify_kios_generation.py`)

模擬了一個真實的機器人任務指令：「撿起 gear1 並將其插入 gearbase_hole1」。
- **模型**：Llama 3.2 1B
- **結果**：模型成功理解了任務描述，並生成了符合邏輯的任務計劃步驟。

---

## 總結與建議

### 方案優勢

- **零成本**：無需支付 OpenAI API 費用。
- **隱私性**：所有數據處理均在本地完成。
- **靈活性**：可根據硬件能力隨時切換更強大的模型（如 Llama 3 8B 或 70B）。

### 後續建議

1. **模型升級**：如果您的硬件具備 8GB 以上顯存，建議將 `OLLAMA_MODEL` 切換為 `llama3:8b` 以獲得更精確的行為樹生成效果。
2. **提示詞微調**：開源模型對提示詞的敏感度與 GPT-4 不同，可能需要根據具體模型的表現微調 `data/prompts/` 下的模板文件。
3. **結構化輸出**：Llama 3.2 1B 在處理複雜 JSON 格式時可能不夠穩定，建議使用支持 Tool Calling 的模型或配合更嚴格的 Output Parser。

通過本次適配，KIOS 項目已具備在完全離線或零預算環境下運行的能力。
