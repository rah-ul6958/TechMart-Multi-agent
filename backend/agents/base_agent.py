from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from backend.utils.llm_client import llm_client


class BaseAgent(ABC):
    def __init__(self, name: str, description: str, system_prompt: str):
        self.name = name
        self.description = description
        self.system_prompt = system_prompt
        self.llm = llm_client

    @abstractmethod
    def get_system_prompt(self) -> str:
        pass

    def generate(
        self,
        query: str,
        context: Optional[List[Dict]] = None,
        history: Optional[List[Dict]] = None,
    ) -> str:
        prompt = self._build_prompt(query, context, history)
        return self.llm.generate(
            prompt=prompt,
            system_instruction=self.get_system_prompt(),
            temperature=0.7,
            max_output_tokens=1500,
        )

    def _build_prompt(
        self,
        query: str,
        context: Optional[List[Dict]] = None,
        history: Optional[List[Dict]] = None,
    ) -> str:
        parts = []

        if context:
            context_text = "\n".join(
                [c.get("content", "") for c in context if c.get("content")]
            )
            parts.append(f"Relevant knowledge base information:\n{context_text}\n")

        if history:
            parts.append("Conversation history:")
            for msg in history[-8:]:
                role = "Customer" if msg.get("role") == "user" else "Assistant"
                parts.append(f"{role}: {msg.get('content', '')}")
            parts.append("")

        parts.append(f"Customer: {query}")

        return "\n".join(parts)

    def _fallback_response(self, query: str) -> str:
        return f"I understand you need help, but I'm having trouble processing your request right now. Please try again or contact our support team."
