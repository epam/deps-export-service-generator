from pydantic import BaseModel

from ..dto import DocumentMetadata

__all__ = ["DocumentMetadataSerializer"]


class DocumentMetadataSerializer(BaseModel):
    def to_model(self) -> DocumentMetadata:
        return DocumentMetadata()
