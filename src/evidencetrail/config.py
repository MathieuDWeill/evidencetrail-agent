from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    allowed_domains: tuple[str, ...]
    max_query_length: int = 500


def load_settings() -> Settings:
    domains = os.getenv(
        "EVIDENCETRAIL_ALLOWED_DOMAINS",
        "wikipedia.org,who.int,oecd.org,un.org,europa.eu,nih.gov,nature.com,arxiv.org",
    )
    max_query_length = int(os.getenv("EVIDENCETRAIL_MAX_QUERY_LENGTH", "500"))
    return Settings(
        allowed_domains=tuple(d.strip() for d in domains.split(",") if d.strip()),
        max_query_length=max_query_length,
    )
