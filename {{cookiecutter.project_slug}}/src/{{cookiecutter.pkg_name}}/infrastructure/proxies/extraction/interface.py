from typing import Protocol

from deps_extracted_data import ExtractedData

__all__ = ["IExtractionProxy"]


class IExtractionProxy(Protocol):
    def get_extracted_data(self, document_id: str) -> ExtractedData:
        pass
