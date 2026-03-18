import os
import json
import getpass
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

# 加載環境變量
load_dotenv()

# 配置 Ollama 參數（如果環境變量未設置，則使用默認值）
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2:1b")
OLLAMA_BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
OLLAMA_API_KEY = os.environ.get("OLLAMA_API_KEY", "ollama")

def run_kios_demo():
    print("=" * 60)
    print("KIOS 項目運行演示：基於本地 LLM 的機器人行為樹生成")
    print("=" * 60)
    
    # 1. 定義演示場景
    print("\n[步驟 1] 定義演示場景與輸入數據...")
    task_instruction = "將紅色齒輪 (gear_red) 從桌子 (table) 移到底座 (base_hole1) 上。"
    start_world_state = {
        "robot": {"hand": "empty", "position": "home"},
        "objects": [
            {"name": "gear_red", "location": "table", "status": "free"},
            {"name": "base_hole1", "location": "base", "status": "empty"}
        ]
    }
    
    print(f"任務指令: {task_instruction}")
    print(f"初始狀態: {json.dumps(start_world_state, ensure_ascii=False)}")

    # 2. 構建 Prompt (模擬 KIOS 內部的 seq_planner 邏輯)
    print("\n[步驟 2] 構建規劃請求 (Prompt)...")
    prompt_template = """你是一個專業的機器人任務規劃專家。請根據當前的世界狀態和任務指令，生成一個行為樹規劃。
    
    世界狀態: {state}
    任務指令: {task}
    
    請以 JSON 格式輸出行為樹，包含以下結構：
    - 根節點為 'Sequence'
    - 子節點包含 'Action: PickUp' 和 'Action: Place'
    
    請直接輸出 JSON 代碼塊。"""
    
    # 3. 調用本地 LLM
    print(f"\n[步驟 3] 調用本地模型 ({OLLAMA_MODEL}) 進行規劃...")
    try:
        llm = ChatOpenAI(
            model=OLLAMA_MODEL,
            temperature=0,
            base_url=OLLAMA_BASE_URL,
            api_key=OLLAMA_API_KEY
        )
        
        prompt = ChatPromptTemplate.from_template(prompt_template)
        chain = prompt | llm | StrOutputParser()
        
        response = chain.invoke({
            "state": json.dumps(start_world_state, ensure_ascii=False),
            "task": task_instruction
        })
        
        print("\n[步驟 4] LLM 生成的行為樹規劃結果:")
        print("-" * 40)
        print(response)
        print("-" * 40)
        
        # 保存結果到文件
        with open("/home/ubuntu/kios/demo_output.txt", "w", encoding="utf-8") as f:
            f.write(response)
            
        print("\n演示完成！結果已保存至 /home/ubuntu/kios/demo_output.txt")
        return True
        
    except Exception as e:
        print(f"\n[錯誤] 運行失敗: {e}")
        return False

if __name__ == "__main__":
    run_kios_demo()
