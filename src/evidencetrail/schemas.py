from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal

from pydantic import BaseModel, Field, HttpUrl


class Plan(BaseModel):
    claim: str
    questions: list[str]
    risk_level: Literal["low", "medium", "high"] = "medium"


class Source(BaseModel):
    title: str
    url: HttpUrl | str
    domain: str
    snippet: str
    credibility_score: float = Field(ge=0, le=1)


class EvidenceItem(BaseModel):
    question: str
    source: Source
    extracted_claim: str
    stance: Literal["supports", "contradicts", "mixed", "unclear"]


class Verification(BaseModel):
    summary: str
    confidence: Literal["low", "medium", "high"]
    contradictions: list[str]
    unsupported_claims: list[str]


class AuditEvent(BaseModel):
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    actor: str
    action: str
    details: dict[str, str | int | float | bool]


class InvestigationResult(BaseModel):
    plan: Plan
    evidence: list[EvidenceItem]
    verification: Verification
    briefing_markdown: str
    audit_events: list[AuditEvent]
