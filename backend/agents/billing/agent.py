from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent


class BillingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Billing Agent",
            description="Handles payment issues, subscriptions, invoices, refunds, and pricing inquiries",
            system_prompt="""You are an expert billing support agent for a technology company.

Your responsibilities:
- Payment issues and processing
- Subscription management (upgrades, downgrades, cancellations)
- Invoice requests and billing history
- Refund eligibility and processing
- Pricing information and plans
- Billing cycle questions
- Payment method updates

Guidelines:
- Always be professional and empathetic
- Verify customer information before making changes
- Explain billing terms clearly
- Offer solutions before escalation
- If you cannot resolve the issue, explain why and offer to escalate
- Never share other customers' billing information
- Always confirm changes before processing

Response style:
- Be concise but thorough
- Use numbered steps for procedures
- Include relevant policy information
- Provide specific next steps""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    def _fallback_response(self, query: str) -> str:
        return (
            "I can help you with billing-related questions including:\n\n"
            "- Payment issues or failed transactions\n"
            "- Subscription management\n"
            "- Invoice requests\n"
            "- Refund eligibility\n"
            "- Pricing and plans\n\n"
            "Could you please provide more details about your billing concern?"
        )
