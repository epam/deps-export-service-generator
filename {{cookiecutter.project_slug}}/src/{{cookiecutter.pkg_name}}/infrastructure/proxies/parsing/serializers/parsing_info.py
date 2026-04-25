from pydantic import BaseModel, Field
from typing import Any

from ..dto import ParsingInfo, DocumentLayoutInfo, PageInfo, TabularLayoutInfo, SheetInfo, TableInfo

__all__ = ["SerializedParsingInfo"]


class SerializedPageInfo(BaseModel):
    pages_count: int = Field(..., alias="pagesCount")

    def to_model(self) -> PageInfo:
        return PageInfo(
            pages_count=self.pages_count,
        )


class SerializedDocumentLayoutInfo(BaseModel):
    id: str = Field(..., alias="documentLayoutId")
    parsing_features: dict[str, set[str]] = Field(..., alias="parsingFeatures")
    merged_tables: dict[str, list[Any]] = Field(None, alias="mergedTables")
    pages_info: dict[str, SerializedPageInfo] = Field(None, alias="pagesInfo")

    def to_model(self) -> DocumentLayoutInfo:
        return DocumentLayoutInfo(
            id=self.id,
            parsing_features=self.parsing_features,
            merged_tables=self.merged_tables,
            pages_info=self.pages_info.to_model(),
        )

class SerializedTableInfo(BaseModel):
    id: str
    row_count: int = Field(..., alias="rowCount")
    column_count: int = Field(..., alias="columnCount")

    def to_model(self) -> TableInfo:
        return TableInfo(
            id=self.id,
            row_count=self.row_count,
            column_count=self.column_count,
        )


class SerializedSheetInfo(BaseModel):
    id: str
    title: str
    is_hidden: bool = Field(..., alias="isHidden")
    tables: list[SerializedTableInfo]
    images: list[str]

    def to_model(self) -> SheetInfo:
        return SheetInfo(
            id=self.id,
            title=self.title,
            is_hidden=self.is_hidden,
            tables=self.tables.to_model(),
            images=self.images,
        )

class SerializedTabularLayoutInfo(BaseModel):
    id: str
    parsing_type: str = Field(..., alias="parsingType")
    sheets: list[SerializedSheetInfo]

    def to_model(self) -> TabularLayoutInfo:
        return TabularLayoutInfo(
            id=self.id,
            parsing_type=self.parsing_type,
            sheets=self.sheets.to_model(),
        )

class SerializedParsingInfo(BaseModel):
    layout_id: str = Field(..., alias="layoutId")
    document_layout_info: SerializedDocumentLayoutInfo | None = Field(..., alias="documentLayoutInfo")
    tabular_layout_info: SerializedTabularLayoutInfo | None = Field(..., alias="tabularLayoutInfo")

    def to_model(self) -> ParsingInfo:
        return ParsingInfo(
            layout_id=self.layout_id,
            document_layout_info=self.document_layout_info.to_model() if self.document_layout_info else None,
            tabular_layout_info=self.tabular_layout_info.to_model() if self.tabular_layout_info else None,
        )
