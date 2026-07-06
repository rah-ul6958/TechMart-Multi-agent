import re
from typing import Tuple, List, Dict, Optional
from backend.agents.billing.agent import BillingAgent
from backend.agents.technical.agent import TechnicalAgent
from backend.agents.product.agent import ProductAgent
from backend.agents.complaint.agent import ComplaintAgent
from backend.agents.faq.agent import FAQAgent
from backend.agents.escalation.agent import EscalationAgent
from backend.utils.llm_client import llm_client
from backend.config.settings import settings

INTENT_KEYWORDS = {
    "billing": [
        "payment", "charge", "bill", "invoice", "subscription", "refund",
        "money", "credit card", "transaction", "receipt", "price", "cost",
        "fee", "renewal", "cancel", "upgrade", "downgrade", "plan",
    ],
    "technical": [
        "login", "password", "error", "bug", "install", "setup", "crash",
        "not working", "loading", "slow", "update", "download", "compatibility",
        "technical", "troubleshoot", "reset", "account access", "sign in",
        "404", "500", "timeout", "broken",
    ],
    "product": [
        "feature", "specification", "compare", "difference", "available",
        "stock", "model", "version", "pro", "max", "recommend", "suggest",
        "alternative", "color", "size", "warranty", "manual", "documentation",
    ],
    "complaint": [
        "complaint", "unhappy", "disappointed", "terrible", "worst",
        "frustrated", "angry", "unacceptable", "poor service", "escalate",
        "manager", "supervisor", "dissatisfied", "broken", "damaged",
        "defective", "waste", "scam", "horrible",
    ],
    "faq": [
        "how to", "what is", "where can", "when does", "policy",
        "return policy", "shipping", "delivery", "hours", "contact",
        "address", "phone", "email", "general", "warranty period",
    ],
}

SENTIMENT_KEYWORDS = {
    "angry": [
        "furious", "outraged", "unacceptable", "scam", "lawsuit",
        "report", "legal", "worst", "horrible", "terrible", "disgusted",
    ],
    "frustrated": [
        "frustrated", "annoyed", "tired of", "sick of", "again",
        "still", "keeps", "never", "always", "impossible",
    ],
    "negative": [
        "bad", "poor", "disappointed", "unhappy", "problem",
        "issue", "broken", "wrong", "failed", "error",
    ],
    "positive": [
        "great", "excellent", "amazing", "love", "perfect",
        "thank", "thanks", "appreciate", "wonderful", "fantastic",
    ],
}


class AgentRouter:
    def __init__(self):
        self.agents = {
            "billing": BillingAgent(),
            "technical": TechnicalAgent(),
            "product": ProductAgent(),
            "complaint": ComplaintAgent(),
            "faq": FAQAgent(),
            "escalation": EscalationAgent(),
        }

    def detect_intent(self, query: str) -> List[str]:
        query_lower = query.lower()
        scores = {}

        for intent, keywords in INTENT_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in query_lower)
            if score > 0:
                scores[intent] = score

        if not scores:
            return ["faq"]

        max_score = max(scores.values())
        threshold = max(1, max_score - 1)
        intents = [intent for intent, score in scores.items() if score >= threshold]

        return intents[:3]

    def detect_sentiment(self, query: str) -> str:
        query_lower = query.lower()
        scores = {}

        for sentiment, keywords in SENTIMENT_KEYWORDS.items():
            score = sum(1 for kw in keywords if kw in query_lower)
            if score > 0:
                scores[sentiment] = score

        if not scores:
            return "neutral"

        return max(scores, key=scores.get)

    def _should_escalate(self, sentiment: str, intents: List[str]) -> bool:
        if sentiment in ("angry", "frustrated"):
            return True
        if "complaint" in intents and sentiment in ("negative", "angry", "frustrated"):
            return True
        return False

    def route(
        self,
        query: str,
        context: Optional[List[Dict]] = None,
        history: Optional[List[Dict]] = None,
    ) -> Tuple[str, str, str, str]:
        intents = self.detect_intent(query)
        sentiment = self.detect_sentiment(query)

        if self._should_escalate(sentiment, intents):
            intents = ["escalation"]

        primary_intent = intents[0]
        agent = self.agents.get(primary_intent, self.agents["faq"])

        response = agent.generate(query=query, context=context, history=history)

        agent_names = [self.agents[i].name for i in intents if i in self.agents]
        agent_label = " & ".join(agent_names) if len(agent_names) > 1 else agent.name

        return response, agent_label, primary_intent, sentiment
