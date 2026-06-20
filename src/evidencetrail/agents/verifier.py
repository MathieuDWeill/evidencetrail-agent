from __future__ import annotations

from evidencetrail.schemas import EvidenceItem, Verification


class VerifierAgent:
    def verify(self, claim: str, evidence: list[EvidenceItem]) -> Verification:
        credible = [e for e in evidence if e.source.credibility_score >= 0.7]
        mixed = [e for e in evidence if e.stance in {"mixed", "contradicts"}]
        confidence = "medium" if credible else "low"
        if len(credible) >= 3 and mixed:
            confidence = "medium"
        if len(credible) >= 4 and not mixed:
            confidence = "high"
        unsupported = [] if evidence else [claim]
        contradictions = [e.extracted_claim for e in mixed[:3]]
        return Verification(
            summary="The available evidence suggests a nuanced answer rather than a simple yes/no.",
            confidence=confidence,
            contradictions=contradictions,
            unsupported_claims=unsupported,
        )
