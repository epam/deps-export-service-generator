from typing import Protocol

from .dto import ParsingInfo

__all__ = ["IParsingProxy"]


class IParsingProxy(Protocol):
    def get_parsing_info(self, file_id: str) -> ParsingInfo:
        pass
