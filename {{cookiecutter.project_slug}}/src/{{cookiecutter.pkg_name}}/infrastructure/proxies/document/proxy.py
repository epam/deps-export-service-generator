from ..shared import GenericDEPSProxy
from .dto import DocumentMetadata
from .exceptions import DocumentProxyError
from .serializers import DocumentMetadataSerializer

__all__ = ["DocumentProxy"]


class DocumentProxy(GenericDEPSProxy):
    SERVICE_PREFIX = "v1/documents"

    def __init__(self, base_url: str, api_key: str, timeout: int, verify_ssl: bool):
        super().__init__(base_url=base_url, api_key=api_key)
        self._timeout = timeout
        self._verify = verify_ssl

    def get_document_metadata(self, document_id: str) -> DocumentMetadata:
        response = self._session.get(
            f"{self._base_url}/{self.SERVICE_PREFIX}/{document_id}/metadata",
            timeout=self._timeout,
            verify=self._verify,
        )
        if not response.ok:
            raise DocumentProxyError(response.content)

        return DocumentMetadataSerializer.parse_obj(response.json()["metadata"]).to_model()

    def delete_document(self, document_id: str) -> None:
        response = self._session.delete(
            f"{self._base_url}/{self.SERVICE_PREFIX}/{document_id}",
            timeout=self._timeout,
            verify=self._verify,
        )
        if not response.ok:
            raise DocumentProxyError(response.content)
