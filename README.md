# EvidenceTrail — Verifiable Research Agent

EvidenceTrail is a capstone-ready AI agent system that turns a messy claim or question into a concise, cited, auditable briefing. It is designed for the Kaggle **AI Agents: Intensive Vibe Coding Capstone Project** and emphasizes real-world value, agent architecture, MCP tool use, safety guardrails, and reproducible deployment.

## Problem

People often need to make decisions from scattered online information: policy changes, product claims, public health announcements, climate or civic issues, and technical debates. A normal chatbot can produce a fluent answer, but it may not show what evidence was used, whether sources agree, or where uncertainty remains.

EvidenceTrail helps by producing a structured briefing with:

- source-backed claims,
- contradictions and uncertainty,
- confidence labels,
- an audit trail of tool calls,
- and explicit refusal behavior for unsupported conclusions.

## Track

Recommended track: **Agents for Good** or **Freestyle**.

## Course concepts demonstrated

This repo is structured to demonstrate at least three required concepts:

1. **Agent / multi-agent system**: Planner, Researcher, Verifier, and Writer agents.
2. **MCP Server**: A local MCP-style tool server exposing search, source scoring, audit logging, and briefing export tools.
3. **Security features**: source allowlist, prompt-injection warnings, no secret commits, rate/input limits, and safe handling of unsupported claims.
4. **Deployability**: Streamlit app, Dockerfile, Makefile, and reproducible setup.
5. **Agent skills / CLI**: command-line interface for running an investigation.

> Note: The implementation is intentionally lightweight so you can iterate quickly. Replace the placeholder LLM and search adapters with Gemini/ADK integrations as you build.

## Architecture

```mermaid
flowchart TD
    U[User claim/question] --> P[Planner Agent]
    P --> R[Researcher Agent]
    R --> T[MCP Tool Server]
    T --> S[Search / Retrieval Tool]
    T --> A[Audit Log Tool]
    R --> V[Verifier Agent]
    V --> G[Guardrails]
    G --> W[Briefing Writer Agent]
    W --> O[Cited Briefing + Audit Trail]
```

## Repository layout

```text
.
├── app.py                         # Streamlit UI
├── cli.py                         # CLI entrypoint
├── pyproject.toml                 # Python project config
├── Dockerfile                     # Deployable container
├── Makefile                       # Common commands
├── .env.example                   # Safe config template
├── docs/
│   ├── ARCHITECTURE.md
│   ├── SECURITY.md
│   └── VIDEO_SCRIPT.md
├── examples/
│   └── sample_briefing.md
├── src/evidencetrail/
│   ├── agents/                    # Planner, researcher, verifier, writer
│   ├── tools/                     # Search, scoring, audit utilities
│   ├── mcp_server/                # MCP-style tool server stub
│   ├── config.py
│   ├── schemas.py
│   └── pipeline.py
└── tests/
    └── test_pipeline.py
```

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
cp .env.example .env
python cli.py "Does remote work improve productivity?"
```

Run the UI:

```bash
streamlit run app.py
```

Run tests:

```bash
pytest -q
```

Docker:

```bash
docker build -t evidencetrail-agent .
docker run -p 8501:8501 evidencetrail-agent
```

## How to iterate

Suggested next steps:

1. Replace `LocalSearchTool` with a real search adapter.
2. Add Gemini/ADK agents in `src/evidencetrail/agents/`.
3. Replace the MCP stub with the official MCP SDK if required by your course materials.
4. Add a public demo URL or keep GitHub setup instructions clear.
5. Record a 5-minute video showing the architecture, guardrails, and demo.

## Safety and limitations

EvidenceTrail is not a legal, medical, financial, or emergency advisor. It summarizes evidence and highlights uncertainty. It should refuse to make unsupported claims or provide professional advice beyond the evidence available.

## License

Apache-2.0 by default. Confirm compatibility with Kaggle competition requirements before final submission.
