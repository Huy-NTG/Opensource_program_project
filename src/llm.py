from langchain_community.llms import Ollama

_llm = None

def get_llm():
    global _llm
    if _llm is None:
        _llm = Ollama(model="qwen2.5")
    return _llm