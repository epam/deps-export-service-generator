from enum import Enum

__all__ = ["DocumentProcessingResult"]


class DocumentProcessingResult(str, Enum):
    COMPLETED = "completed"
    FAILED = "failed"
