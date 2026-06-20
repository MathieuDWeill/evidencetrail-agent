from __future__ import annotations

from evidencetrail.agents.planner import PlannerAgent
from evidencetrail.agents.researcher import ResearcherAgent
from evidencetrail.agents.verifier import VerifierAgent
from evidencetrail.agents.writer import WriterAgent
from evidencetrail.config import load_settings
from evidencetrail.schemas import InvestigationResult
from evidencetrail.tools.audit import AuditLog
from evidencetrail.tools.search import LocalSearchTool


def run_investigation(claim: str) -> InvestigationResult:
    audit = AuditLog()
    settings = load_settings()

    audit.record("system", "load_settings", allowed_domains=len(settings.allowed_domains))
    plan = PlannerAgent().plan(claim)
    audit.record("planner", "created_plan", questions=len(plan.questions), risk_level=plan.risk_level)

    search_tool = LocalSearchTool(settings)
    evidence = ResearcherAgent(search_tool).collect(plan)
    audit.record("researcher", "collected_evidence", evidence_items=len(evidence))

    verification = VerifierAgent().verify(plan.claim, evidence)
    audit.record("verifier", "verified_evidence", confidence=verification.confidence)

    briefing = WriterAgent().write(plan, evidence, verification)
    audit.record("writer", "wrote_briefing", characters=len(briefing))

    return InvestigationResult(
        plan=plan,
        evidence=evidence,
        verification=verification,
        briefing_markdown=briefing,
        audit_events=audit.events,
    )
