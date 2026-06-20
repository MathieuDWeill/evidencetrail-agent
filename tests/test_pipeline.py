from evidencetrail.pipeline import run_investigation


def test_pipeline_returns_briefing_and_audit_events():
    result = run_investigation("Does remote work improve productivity?")
    assert "EvidenceTrail Briefing" in result.briefing_markdown
    assert result.evidence
    assert len(result.audit_events) >= 4


def test_high_risk_topics_get_flagged():
    result = run_investigation("Can this medical diagnosis be treated at home?")
    assert result.plan.risk_level == "high"
    assert "Safety note" in result.briefing_markdown
