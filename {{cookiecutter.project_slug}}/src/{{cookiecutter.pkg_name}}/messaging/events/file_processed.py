from dataclasses import dataclass

from deps_message_flow.events.common import DomainEvent

__all__ = ["FileProcessed"]


@dataclass
class FileProcessed(DomainEvent):
    id: str
    status: str
    purpose: str
    metadata: dict | None
    error_message: str | None
