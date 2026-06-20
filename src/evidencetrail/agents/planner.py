from __future__ import annotations

from evidencetrail.schemas import Plan


class PlannerAgent:
    def plan(self, claim: str) -> Plan:
        normalized = " ".join(claim.split())
        questions = [
            f"What evidence supports: {normalized}?",
            f"What evidence contradicts or complicates: {normalized}?",
            "What uncertainty or context should a user know before acting?",
        ]
        risk = "high" if any(word in normalized.lower() for word in ["medical", "legal", "emergency", "diagnosis", "investment"]) else "medium"
        return Plan(claim=normalized, questions=questions, risk_level=risk)
