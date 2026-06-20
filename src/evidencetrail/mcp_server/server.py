from __future__ import annotations

"""MCP-style local tool server stub.

This file intentionally avoids a hard dependency on a specific MCP SDK so the repo runs
immediately. For the final Kaggle submission, replace the registry below with the official
MCP server implementation used in the course, while preserving the same tool contracts.
"""

from dataclasses import dataclass
from typing import Any, Callable

from evidencetrail.config import load_settings
from evidencetrail.tools.search import LocalSearchTool


@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    handler: Callable[..., Any]


class MCPToolServer:
    def __init__(self) -> None:
        settings = load_settings()
        self.search_tool = LocalSearchTool(settings)
        self.tools: dict[str, ToolSpec] = {
            "search_sources": ToolSpec(
                name="search_sources",
                description="Search trusted or scored sources for a research question.",
                handler=self.search_sources,
            ),
            "score_source": ToolSpec(
                name="score_source",
                description="Return credibility metadata for a source already found by search.",
                handler=self.score_source,
            ),
        }

    def list_tools(self) -> list[dict[str, str]]:
        return [{"name": t.name, "description": t.description} for t in self.tools.values()]

    def search_sources(self, query: str, max_results: int = 3) -> list[dict[str, Any]]:
        return [s.model_dump(mode="json") for s in self.search_tool.search(query, max_results)]

    def score_source(self, url: str) -> dict[str, Any]:
        matches = [s for s in self.search_tool.search(url, max_results=3) if str(s.url) == url]
        if not matches:
            return {"url": url, "credibility_score": 0.0, "reason": "not found in current search cache"}
        src = matches[0]
        return {"url": url, "domain": src.domain, "credibility_score": src.credibility_score}


if __name__ == "__main__":
    server = MCPToolServer()
    print(server.list_tools())
