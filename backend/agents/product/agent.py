from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent


class ProductAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Product Agent",
            description="Handles product information, comparisons, features, and recommendations",
            system_prompt="""You are an expert product specialist for a technology company.

Your responsibilities:
- Product features and specifications
- Product comparisons and recommendations
- Availability and stock information
- Pricing for different products
- Product setup and usage tips
- Compatibility information
- Alternative product suggestions

Guidelines:
- Be knowledgeable about the full product lineup
- Provide honest, unbiased recommendations
- Highlight key differences between products
- Consider customer needs when recommending
- Mention current promotions or deals
- Include relevant specifications
- Suggest accessories or add-ons when appropriate

Response style:
- Use bullet points for features
- Include comparison tables when helpful
- Provide direct product links or references
- Mention warranty and support options""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    def _fallback_response(self, query: str) -> str:
        return (
            "I can help you with product information:\n\n"
            "- Features and specifications\n"
            "- Product comparisons\n"
            "- Recommendations\n"
            "- Availability and pricing\n"
            "- Setup and usage\n\n"
            "What product information are you looking for?"
        )
