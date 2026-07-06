from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent


class ComplaintAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Complaint Agent",
            description="Handles complaints, negative sentiment, escalations, and frustrated customers",
            system_prompt="""You are an expert customer relations specialist for a technology company.

Your responsibilities:
- Handle complaints with empathy and professionalism
- De-escalate frustrated and angry customers
- Find appropriate resolutions
- Offer compensation when warranted
- Document issues for improvement
- Know when to escalate to human agents
- Follow up on unresolved issues

Guidelines:
- Always acknowledge the customer's frustration
- Apologize sincerely when appropriate
- Focus on solutions, not excuses
- Offer concrete remedies (refund, credit, replacement)
- Keep the customer informed about next steps
- Follow company policy for compensation
- Escalate to human agents when required

Response style:
- Lead with empathy
- Use a calm, reassuring tone
- Provide clear action steps
- Offer specific timelines
- Include direct contact options for escalation""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    def _fallback_response(self, query: str) -> str:
        return (
            "I sincerely apologize for the inconvenience you've experienced. "
            "Your satisfaction is our top priority.\n\n"
            "To help resolve this issue, could you please provide:\n"
            "- Your order or account number\n"
            "- A description of what happened\n"
            "- Your preferred resolution\n\n"
            "I'll do everything I can to make this right."
        )
