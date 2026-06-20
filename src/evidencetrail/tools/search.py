from __future__ import annotations

from evidencetrail.config import Settings
from evidencetrail.schemas import Source
from evidencetrail.tools.source_scoring import domain_from_url, score_source


class LocalSearchTool:
    """Tiny deterministic search stub for demos and tests.

    Replace this with a Gemini/Google Search/SerpAPI/Tavily adapter before final submission.
    """

    FIXTURE_SOURCES = [
        {
            "title": "Remote work and productivity overview",
            "url": "https://www.oecd.org/employment/remote-work-productivity",
            "snippet": "Remote work can improve productivity for some knowledge workers, but outcomes depend on management, collaboration practices, and job type.",
        },
        {
            "title": "Hybrid work research summary",
            "url": "https://www.nature.com/articles/hybrid-work-study",
            "snippet": "Hybrid work evidence is mixed: flexibility may improve satisfaction while coordination costs can reduce team-level performance.",
        },
        {
            "title": "General encyclopedia background",
            "url": "https://en.wikipedia.org/wiki/Remote_work",
            "snippet": "Remote work is a work arrangement where employees do not commute to a central workplace.",
        },
    ]

    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def search(self, query: str, max_results: int = 3) -> list[Source]:
        safe_query = query[: self.settings.max_query_length]
        _ = safe_query  # Placeholder for real adapter.
        results: list[Source] = []
        for item in self.FIXTURE_SOURCES[:max_results]:
            url = item["url"]
            results.append(
                Source(
                    title=item["title"],
                    url=url,
                    domain=domain_from_url(url),
                    snippet=item["snippet"],
                    credibility_score=score_source(url, self.settings.allowed_domains),
                )
            )
        return results
