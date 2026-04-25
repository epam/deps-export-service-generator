from ..shared import GenericDEPSProxy
from .exceptions import FileStorageProxyError

__all__ = ["FileStorageProxy"]


class FileStorageProxy(GenericDEPSProxy):
    SERVICE_PREFIX = "file"

    def download_content(self, file_path: str) -> bytes:
        response = self._session.get(
            self._get_url(file_path),
            timeout=60,
            verify=False,
        )
        if response.ok:
            return response.content

        raise FileStorageProxyError(response.content)

    def _get_url(self, file_path: str) -> str:
        return "/".join((self._base_url, self.SERVICE_PREFIX, file_path)).rstrip("/")
