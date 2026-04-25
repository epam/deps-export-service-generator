from dataclasses import dataclass
from typing import Optional

from deps_message_flow.events.common import DomainEvent

from .document_processing_result import DocumentProcessingResult

__all__ = ["DocumentProcessed"]


@dataclass
class DocumentProcessed(DomainEvent):
    document_id: str
    document_type_code: str
    processing_result: DocumentProcessingResult
    error_message: Optional[str] = None
