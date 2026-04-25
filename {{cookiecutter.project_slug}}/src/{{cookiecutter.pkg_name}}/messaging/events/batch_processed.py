from dataclasses import dataclass
from typing import Optional

from deps_message_flow.events.common import DomainEvent

from {{ cookiecutter.pkg_name }}.application import ProcessedFile, ProcessedFileDict

__all__ = ["BatchProcessed"]


@dataclass
class BatchProcessed(DomainEvent):
    id: str
    status: str
    error_message: Optional[str]
    files: list[ProcessedFile]

    def __init__(
        self,
        id: str,  # noqa: WPS125
        status: str,
        error_message: Optional[str],
        files: list[ProcessedFileDict],
    ) -> None:
        self.id = id
        self.status = status
        self.error_message = error_message
        self.files = [ProcessedFile(**file) for file in files]
