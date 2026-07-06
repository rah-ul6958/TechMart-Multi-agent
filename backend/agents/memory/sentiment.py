from typing import List, Dict
from backend.utils.llm_client import llm_client


class SentimentAnalyzer:
    def __init__(self):
        self.llm = llm_client

    def analyze(self, text: str) -> dict:
        prompt = f"""Analyze the sentiment of this customer message and return a JSON response:
        
Message: "{text}"

Return ONLY a JSON object with these fields:
- sentiment: one of "positive", "neutral", "negative", "frustrated", "angry"
- confidence: a number between 0 and 1
- emotions: list of detected emotions

Example: {{"sentiment": "frustrated", "confidence": 0.85, "emotions": ["frustration", "impatience"]}}"""

        response = self.llm.generate(
            prompt=prompt,
            system_instruction="You are a sentiment analysis expert. Return only valid JSON.",
            temperature=0.2,
            max_output_tokens=100,
        )

        try:
            import json
            import re
            json_match = re.search(r'\{[^{}]*\}', response)
            if json_match:
                return json.loads(json_match.group())
        except Exception:
            pass

        return {"sentiment": "neutral", "confidence": 0.5, "emotions": []}
