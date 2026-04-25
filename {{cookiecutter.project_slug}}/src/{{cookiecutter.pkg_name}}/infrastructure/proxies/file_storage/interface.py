from typing import Protocol

__all__ = ["IFileStorageProxy"]


class IFileStorageProxy(Protocol):
    def download_content(self, file_path: str) -> bytes:
        pass
