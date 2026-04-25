from typing import Protocol

from deps_unified_data import UnifiedData

__all__ = ["IUnifierProxy"]


class IUnifierProxy(Protocol):
    def get_unified_data(self, document_id: str) -> UnifiedData:
        pass
