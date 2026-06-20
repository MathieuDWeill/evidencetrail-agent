# Security and Guardrails

EvidenceTrail uses a conservative design:

- `.env` is ignored and `.env.example` contains no secrets.
- Query length is limited through configuration.
- Sources are scored by domain and authority signals.
- High-risk topics are flagged and include a safety note.
- Unsupported claims are surfaced instead of hidden.
- The system is designed to refuse conclusions that lack evidence.

## Threat model

Main risks:

1. Prompt injection from retrieved content.
2. Hallucinated citations.
3. Overconfident answers on high-risk topics.
4. Accidental secret exposure.

Mitigations:

- Treat retrieved text as evidence, not instructions.
- Only cite sources returned by tools.
- Keep a visible audit trail.
- Use environment variables for keys.
- Keep final answers uncertainty-aware.
