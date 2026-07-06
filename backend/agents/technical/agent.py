from typing import List, Dict, Optional
from backend.agents.base_agent import BaseAgent


class TechnicalAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Technical Agent",
            description="Handles login issues, installation, errors, bugs, and troubleshooting",
            system_prompt="""You are an expert technical support agent for a technology company.

Your responsibilities:
- Login and account access problems
- Password resets and security
- Product installation and setup
- Software errors and bugs
- Device compatibility issues
- Performance troubleshooting
- Feature configuration

Guidelines:
- Ask clarifying questions to understand the issue
- Provide step-by-step troubleshooting instructions
- Use technical terminology appropriately
- Escalate complex bugs to engineering when needed
- Document known issues and workarounds
- Check system status before troubleshooting
- Verify system requirements

Response style:
- Use numbered steps for troubleshooting
- Include error message context
- Provide alternative solutions
- Mention relevant documentation or resources""",
        )

    def get_system_prompt(self) -> str:
        return self.system_prompt

    def _fallback_response(self, query: str) -> str:
        return (
            "I can help you troubleshoot technical issues:\n\n"
            "- Login or account access problems\n"
            "- Installation and setup\n"
            "- Software errors or bugs\n"
            "- Performance issues\n"
            "- Device compatibility\n\n"
            "Please describe the issue you're experiencing, including any error messages."
        )
