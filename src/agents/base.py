from typing import Dict
from src.llm.provider import LLMClient

class BaseAgent:
    def __init__(self, name: str, system_prompt: str, llm: LLMClient):
        self.name = name
        self.system_prompt = system_prompt
        self.llm = llm

    def ask(self, task_prompt: str, context: Dict) -> str:
        messages = [
            {"role": "system", "content": self.system_prompt},
            {"role": "user", "content": task_prompt},
            {"role": "user", "content": f"Context:
{context}"}
        ]
        return self.llm.chat(messages)
