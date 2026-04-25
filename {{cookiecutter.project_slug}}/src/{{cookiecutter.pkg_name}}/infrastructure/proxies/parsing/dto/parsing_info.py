from dataclasses import dataclass
from typing import Any

__all__ = ["ParsingInfo"]


@dataclass
class PageInfo:
    pages_count: int


@dataclass
class DocumentLayoutInfo:
    id: str
    parsing_features: dict[str, set[str]]
    merged_tables: dict[str, list[Any]]
    pages_info: dict[str, PageInfo]


@dataclass
class TableInfo:
    id: str
    row_count: int
    column_count: int


@dataclass
class SheetInfo:
    id: str
    title: str
    is_hidden: bool
    tables: list[TableInfo]
    images: list[str]


@dataclass
class TabularLayoutInfo:
    id: str
    parsing_type: str
    sheets: list[SheetInfo]


@dataclass
class ParsingInfo:
    layout_id: str
    document_layout_info: DocumentLayoutInfo | None
    tabular_layout_info: TabularLayoutInfo | None
