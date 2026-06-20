from __future__ import annotations

import streamlit as st

from evidencetrail.pipeline import run_investigation

st.set_page_config(page_title="EvidenceTrail", page_icon="🔎", layout="wide")
st.title("🔎 EvidenceTrail")
st.caption("A verifiable research agent that turns messy claims into cited, auditable briefings.")

claim = st.text_area(
    "Claim or question to investigate",
    value="Does remote work improve productivity?",
    height=100,
)

if st.button("Investigate", type="primary"):
    if not claim.strip():
        st.warning("Enter a claim or question first.")
    else:
        with st.spinner("Planning, researching, verifying, and writing..."):
            result = run_investigation(claim)
        st.subheader("Briefing")
        st.markdown(result.briefing_markdown)
        with st.expander("Audit trail"):
            for event in result.audit_events:
                st.json(event.model_dump())
