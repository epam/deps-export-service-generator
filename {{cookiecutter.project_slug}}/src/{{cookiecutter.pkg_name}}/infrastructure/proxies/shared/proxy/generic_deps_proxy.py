from .abstarct_rest_client import AbstractRESTClient
from .deps_api_key_auth import DEPSApiKeyAuth

__all__ = ["GenericDEPSProxy"]


class GenericDEPSProxy(AbstractRESTClient):
    def __init__(self, base_url: str, api_key: str) -> None:
        super().__init__(base_url=base_url)

        self._api_key = api_key

        self._initialize()

    def _set_authentication(self) -> None:
        self._session.auth = DEPSApiKeyAuth(self._api_key)
