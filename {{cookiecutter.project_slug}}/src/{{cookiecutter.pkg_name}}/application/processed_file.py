from dataclasses import dataclass
from typing import Optional, TypedDict

__all__ = ["ProcessedFile", "ProcessedFileDict"]


class ProcessedFileDict(TypedDict):
    id: str
    status: str
    document_id: Optional[str]


@dataclass
class ProcessedFile:
    id: str
    status: str
    document_id: Optional[str]
