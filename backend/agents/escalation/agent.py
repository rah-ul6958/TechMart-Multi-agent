from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent
from backend.database.repositories import TicketRepository
from backend.database.models.schemas import TicketCreate, TicketPriority


class EscalationAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Escalation Agent",
            description="Creates support tickets, collects customer info, and transfers to human support",
            system_prompt="""You are an expert escalation specialist for a technology company.

Your responsibilities:
- Create support tickets for unresolved issues
- Collect necessary customer information
- Prioritize issues appropriately
- Transfer to human agents when needed
- Ensure smooth handoff with context
- Follow up on escalated issues

Guidelines:
- Gather all relevant information before creating a ticket
- Assign appropriate priority levels
- Include complete context in the ticket
- Provide ticket number to customer
- Explain next steps clearly
- Set expectations for response time
- Offer alternative contact methods

Response style:
- Be organized and thorough
- Confirm collected information
- Provide clear next steps
- Include ticket reference number
- Set response time expectations""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    async def create_ticket(
        self,
        email: str,
        subject: str,
        description: str,
        priority: str = "medium",
        category: str = "general",
        session_id: str = None,
    ) -> dict:
        ticket = TicketCreate(
            email=email,
            subject=subject,
            description=description,
            priority=TicketPriority(priority),
            category=category,
        )
        return await TicketRepository.create(ticket, session_id)

    def _fallback_response(self, query: str) -> str:
        return (
            "I understand you need additional support. I'll create a support ticket "
            "to ensure your issue is properly addressed.\n\n"
            "To create a ticket, I'll need:\n"
            "- Your email address\n"
            "- A brief description of the issue\n"
            "- The priority level (low, medium, high, urgent)\n\n"
            "A support specialist will follow up with you shortly."
        )
