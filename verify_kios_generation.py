import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from kios_agent.kios_graph import seq_planner_chain

load_dotenv()

def verify_generation():
    print("=" * 60)
    print("驗證 KIOS 行為樹生成 (使用本地 Ollama)")
    print("=" * 60)
    
    # 匹配 seq_planner 模板所需的變量
    inputs = {
        "start_world_state": "robot hand is empty, gear1 is on the table, gearbase_hole1 is empty.",
        "task_instruction": "Pick up the gear1 and insert it into the gearbase_hole1.",
        "user_feedback": "None"
    }
    
    print("\n正在調用 LLM 鏈...")
    try:
        # 使用我們修改過的 seq_planner_chain
        response = seq_planner_chain.invoke(inputs)
        
        print("\nLLM 生成的響應:")
        print("-" * 40)
        print(response)
        print("-" * 40)
        
        # seq_planner_chain 輸出的是字符串列表或描述，我們檢查是否有內容
        if response and len(response) > 0:
            print("\n✓ 成功生成任務計劃！")
        else:
            print("\n✗ 生成內容為空。")
            
        return True
    except Exception as e:
        print(f"\n✗ 發生錯誤: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    verify_generation()
