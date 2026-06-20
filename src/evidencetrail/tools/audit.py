from __future__ import annotations

from evidencetrail.schemas import AuditEvent


class AuditLog:
    def __init__(self) -> None:
        self.events: list[AuditEvent] = []

    def record(self, actor: str, action: str, **details: str | int | float | bool) -> None:
        self.events.append(AuditEvent(actor=actor, action=action, details=details))
