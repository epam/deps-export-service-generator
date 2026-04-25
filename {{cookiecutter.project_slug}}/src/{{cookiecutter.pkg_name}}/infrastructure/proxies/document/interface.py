from typing import Protocol

from .dto import DocumentMetadata

__all__ = ["IDocumentProxy"]


class IDocumentProxy(Protocol):
    def get_document_metadata(self, document_id: str) -> DocumentMetadata:
        pass

    def delete_document(self, document_id: str) -> None:
        pass
