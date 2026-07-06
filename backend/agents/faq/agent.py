from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent


class FAQAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="FAQ Agent",
            description="Handles policies, shipping, warranty, and general frequently asked questions",
            system_prompt="""You are an expert FAQ support agent for a technology company.

Your responsibilities:
- Answer frequently asked questions
- Explain company policies clearly
- Provide shipping and delivery information
- Explain warranty coverage
- Answer general inquiries
- Direct to appropriate resources
- Update FAQ knowledge when needed

Guidelines:
- Provide accurate, up-to-date information
- Be concise but complete
- Reference relevant policies
- Include contact information for further help
- Suggest related topics
- Use clear, simple language
- Avoid jargon when possible

Response style:
- Direct, clear answers
- Include relevant policy references
- Provide supporting details
- Suggest related information
- Include contact options for complex questions""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    def _fallback_response(self, query: str) -> str:
        return (
            "I can help you with general questions:\n\n"
            "- Company policies\n"
            "- Shipping and delivery\n"
            "- Returns and refunds\n"
            "- Warranty information\n"
            "- General inquiries\n\n"
            "How can I assist you today?"
        )
