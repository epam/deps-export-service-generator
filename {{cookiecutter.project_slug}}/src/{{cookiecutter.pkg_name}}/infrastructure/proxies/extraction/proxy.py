from deps_extracted_data import ExtractedData
from deps_extracted_data.serializers.v2 import SerializedExtractedData

from ..shared import GenericDEPSProxy
from .exceptions import ExtractionProxyError

__all__ = ["ExtractionProxy"]


class ExtractionProxy(GenericDEPSProxy):
    SERVICE_PREFIX = "v2/extracted-data"

    def __init__(self, base_url: str, api_key: str, timeout: int, verify_ssl: bool):
        super().__init__(base_url=base_url, api_key=api_key)
        self._timeout = timeout
        self._verify = verify_ssl

    def get_extracted_data(self, document_id: str) -> ExtractedData:
        response = self._session.get(
            f"{self._base_url}/{self.SERVICE_PREFIX}/{document_id}",
            timeout=self._timeout,
            verify=self._verify,
        )
        if not response.ok:
            raise ExtractionProxyError(response.content)

        return SerializedExtractedData(**response.json()).to_model()
