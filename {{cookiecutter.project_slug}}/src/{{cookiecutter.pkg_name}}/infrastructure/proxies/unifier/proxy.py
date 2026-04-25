from http import HTTPStatus

from deps_unified_data import UnifiedData
from deps_unified_data.serializers import SerializedUnifiedData

from ..shared import GenericDEPSProxy
from .exceptions import UnifierProxyError

__all__ = ["UnifierProxy"]


class UnifierProxy(GenericDEPSProxy):
    SERVICE_PREFIX = "v1/unified_data"

    def __init__(self, base_url: str, api_key: str, timeout: int, verify_ssl: bool) -> None:
        super().__init__(base_url=base_url, api_key=api_key)
        self._timeout = timeout
        self._verify = verify_ssl

    def get_unified_data(self, document_id: str) -> UnifiedData:
        url = f"{self._base_url}/{self.SERVICE_PREFIX}/{document_id}"
        response = self._session.get(url, timeout=self._timeout, verify=self._verify)

        if response.status_code != HTTPStatus.OK:
            raise UnifierProxyError(response.content)

        return SerializedUnifiedData(**response.json()).to_model()
