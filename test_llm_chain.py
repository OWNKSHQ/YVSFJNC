import os
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

def test_ollama_connectivity():
    print("=" * 60)
    print("測試 Ollama 連接性")
    print("=" * 60)
    
    model = os.environ.get("OLLAMA_MODEL", "llama3.2:1b")
    base_url = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    api_key = os.environ.get("OLLAMA_API_KEY", "ollama")
    
    print(f"模型: {model}")
    print(f"Base URL: {base_url}")
    
    try:
        llm = ChatOpenAI(
            model=model,
            temperature=0,
            base_url=base_url,
            api_key=api_key
        )
        
        prompt = ChatPromptTemplate.from_template("Say 'Ollama is ready' if you can hear me.")
        chain = prompt | llm | StrOutputParser()
        
        response = chain.invoke({})
        print(f"\n響應: {response}")
        return True
    except Exception as e:
        print(f"\n錯誤: {e}")
        return False

if __name__ == "__main__":
    test_ollama_connectivity()
