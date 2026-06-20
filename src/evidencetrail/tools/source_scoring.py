from __future__ import annotations

from urllib.parse import urlparse


def domain_from_url(url: str) -> str:
    host = urlparse(url).netloc.lower()
    return host.removeprefix("www.")


def score_source(url: str, allowed_domains: tuple[str, ...]) -> float:
    domain = domain_from_url(url)
    if any(domain == allowed or domain.endswith("." + allowed) for allowed in allowed_domains):
        return 0.9
    if domain.endswith(".gov") or domain.endswith(".edu"):
        return 0.85
    if domain.endswith(".org"):
        return 0.7
    return 0.45
