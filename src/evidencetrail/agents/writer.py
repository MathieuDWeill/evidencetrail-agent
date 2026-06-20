from __future__ import annotations

from evidencetrail.schemas import EvidenceItem, Plan, Verification


class WriterAgent:
    def write(self, plan: Plan, evidence: list[EvidenceItem], verification: Verification) -> str:
        lines: list[str] = []
        lines.append(f"# EvidenceTrail Briefing: {plan.claim}")
        lines.append("")
        lines.append(f"**Confidence:** {verification.confidence}")
        lines.append(f"**Risk level:** {plan.risk_level}")
        lines.append("")
        lines.append("## Bottom line")
        lines.append(verification.summary)
        if plan.risk_level == "high":
            lines.append("")
            lines.append("> Safety note: this topic may require professional advice. EvidenceTrail can summarize sources, not replace an expert.")
        lines.append("")
        lines.append("## Evidence")
        for idx, item in enumerate(evidence, start=1):
            lines.append(
                f"{idx}. **{item.stance.title()}** — {item.extracted_claim} "
                f"([source]({item.source.url}), score: {item.source.credibility_score:.2f})"
            )
        lines.append("")
        lines.append("## Contradictions / nuance")
        if verification.contradictions:
            for c in verification.contradictions:
                lines.append(f"- {c}")
        else:
            lines.append("- No direct contradiction found in the current evidence set.")
        lines.append("")
        lines.append("## Unsupported claims")
        if verification.unsupported_claims:
            for u in verification.unsupported_claims:
                lines.append(f"- {u}")
        else:
            lines.append("- No unsupported core claim detected in this demo run.")
        return "\n".join(lines)
