from __future__ import annotations

import typer
from rich.console import Console
from rich.markdown import Markdown

from evidencetrail.pipeline import run_investigation

app = typer.Typer(help="Run an EvidenceTrail investigation from the command line.")
console = Console()


@app.command()
def investigate(claim: str) -> None:
    """Investigate a claim and print a cited briefing."""
    result = run_investigation(claim)
    console.print(Markdown(result.briefing_markdown))


if __name__ == "__main__":
    app()
