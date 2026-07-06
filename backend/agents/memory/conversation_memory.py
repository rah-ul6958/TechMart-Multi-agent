from typing import List, Dict, Optional
from backend.utils.llm_client import llm_client


class ConversationMemory:
    def __init__(self, max_history: int = 20):
        self.max_history = max_history

    def get_context(
        self,
        messages: List[Dict],
        max_messages: int = None,
    ) -> str:
        limit = max_messages or self.max_history
        recent = messages[-limit:]

        context_parts = []
        for msg in recent:
            role = "Customer" if msg.get("role") == "user" else "Assistant"
            context_parts.append(f"{role}: {msg.get('content', '')}")

        return "\n".join(context_parts)

    def summarize_conversation(self, messages: List[Dict]) -> str:
        if not messages:
            return "New conversation"

        conversation_text = "\n".join([
            f"{'User' if m.get('role') == 'user' else 'AI'}: {m.get('content', '')}"
            for m in messages[-10:]
        ])

        summary = llm_client.generate(
            prompt=f"Summarize this conversation in one short sentence (under 10 words):\n\n{conversation_text}",
            system_instruction="You are a conversation summarizer. Be concise.",
            temperature=0.3,
            max_output_tokens=50,
        )
        return summary

    def extract_key_points(self, messages: List[Dict]) -> List[str]:
        if not messages:
            return []

        conversation_text = "\n".join([
            f"{'User' if m.get('role') == 'user' else 'AI'}: {m.get('content', '')}"
            for m in messages
        ])

        response = llm_client.generate(
            prompt=f"Extract the 3-5 key points from this conversation as a bullet list:\n\n{conversation_text}",
            system_instruction="Extract key facts, requests, and resolutions. Be concise.",
            temperature=0.3,
            max_output_tokens=200,
        )

        points = [line.strip("- ").strip() for line in response.split("\n") if line.strip().startswith("-")]
        return points[:5]
