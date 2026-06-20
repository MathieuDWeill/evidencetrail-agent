from __future__ import annotations

from evidencetrail.schemas import EvidenceItem, Plan
from evidencetrail.tools.search import LocalSearchTool


class ResearcherAgent:
    def __init__(self, search_tool: LocalSearchTool) -> None:
        self.search_tool = search_tool

    def collect(self, plan: Plan) -> list[EvidenceItem]:
        evidence: list[EvidenceItem] = []
        for question in plan.questions[:2]:
            for source in self.search_tool.search(question, max_results=2):
                stance = "mixed" if "mixed" in source.snippet.lower() else "supports"
                if "contradict" in question.lower() or "complicates" in question.lower():
                    stance = "mixed"
                evidence.append(
                    EvidenceItem(
                        question=question,
                        source=source,
                        extracted_claim=source.snippet,
                        stance=stance,
                    )
                )
        return evidence
