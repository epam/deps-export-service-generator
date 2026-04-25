
from ..shared import GenericDEPSProxy
from .exceptions import ParsingProxyError
from .dto import ParsingInfo
from .serializers import SerializedParsingInfo
from deps_document_layout.model import DocumentLayout
from deps_document_layout.serializers.document_layout import SerializedDocumentLayout

__all__ = ["ParsingProxy"]


class ParsingProxy(GenericDEPSProxy):
    SERVICE_PREFIX = "v5/files"

    def __init__(self, base_url: str, api_key: str, timeout: int, verify_ssl: bool):
        super().__init__(base_url=base_url, api_key=api_key)
        self._timeout = timeout
        self._verify = verify_ssl

    def get_parsing_info(self, file_id: str) -> ParsingInfo:
        response = self._session.get(
            f"{self._base_url}/{self.SERVICE_PREFIX}/{file_id}/parsing-info",
            timeout=self._timeout,
            verify=self._verify,
        )
        if not response.ok:
            raise ParsingProxyError(response.content)

        return SerializedParsingInfo(**response.json()).to_model()
    
    def get_parsed_data(self, file_id: str) -> DocumentLayout:
        response = self._session.get(
            f"{self._base_url}/{self.SERVICE_PREFIX}/{file_id}/document-layout",
            timeout=self._timeout,
            verify=self._verify,
        )
        if not response.ok:
            raise ParsingProxyError(response.content)

        return SerializedDocumentLayout(**response.json()).to_model()
