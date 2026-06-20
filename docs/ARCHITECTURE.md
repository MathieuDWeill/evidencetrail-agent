# Architecture

EvidenceTrail uses a small multi-agent pipeline:

1. **Planner Agent** converts a user claim into research questions and assigns a risk level.
2. **Researcher Agent** calls MCP-style tools to collect candidate sources.
3. **Verifier Agent** checks source credibility, contradictions, and unsupported claims.
4. **Writer Agent** produces the final cited briefing and avoids overclaiming.
5. **Audit Log** records each major action so the demo can show transparency.

## Why agents?

The task is not a single completion. It requires planning, tool use, evidence collection, verification, and safe final synthesis. Splitting responsibilities makes the system easier to test, explain, and improve.

## MCP tools

The `src/evidencetrail/mcp_server/server.py` file exposes tool contracts for:

- `search_sources`
- `score_source`

Replace the stub with the official MCP SDK implementation during final integration.
