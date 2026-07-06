import time
import json
import logging
from typing import List, Dict, Optional
from google import genai
from backend.config.settings import settings

logger = logging.getLogger(__name__)


class LLMClient:
    def __init__(self):
        self.client = None
        self.model = settings.GEMINI_MODEL
        self._init_client()

    def _init_client(self):
        if settings.GEMINI_API_KEY:
            try:
                self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
                logger.info(f"LLM client initialized with model: {self.model}")
            except Exception as e:
                logger.error(f"Failed to initialize LLM client: {e}")

    def generate(
        self,
        prompt: str,
        system_instruction: str = None,
        temperature: float = 0.7,
        max_output_tokens: int = 2000,
    ) -> str:
        if not self.client:
            return "I'm sorry, the AI service is currently unavailable. Please try again later."

        try:
            config = genai.types.GenerateContentConfig(
                temperature=temperature,
                max_output_tokens=max_output_tokens,
            )
            if system_instruction:
                config.system_instruction = system_instruction

            start = time.time()
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config=config,
            )
            elapsed = time.time() - start
            logger.info(f"LLM response generated in {elapsed:.2f}s")

            return response.text
        except Exception as e:
            logger.error(f"LLM generation failed: {e}")
            return "I'm sorry, I encountered an error processing your request. Please try again."

    def generate_with_history(
        self,
        messages: List[Dict],
        system_instruction: str = None,
        temperature: float = 0.7,
    ) -> str:
        if not self.client:
            return "I'm sorry, the AI service is currently unavailable."

        prompt_parts = []
        for msg in messages:
            role = "Customer" if msg.get("role") == "user" else "Assistant"
            prompt_parts.append(f"{role}: {msg.get('content', '')}")

        prompt = "\n".join(prompt_parts)
        return self.generate(prompt, system_instruction, temperature)


llm_client = LLMClient()
