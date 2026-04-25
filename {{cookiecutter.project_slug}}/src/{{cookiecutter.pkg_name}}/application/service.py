import logging

from .processed_file import ProcessedFile

__all__ = ["{{ cookiecutter.class_name }}"]


class {{ cookiecutter.class_name }}:
    def __init__(self):
        self._logger = logging.getLogger(self.__class__.__name__)

    def export_document(self, document_id: str, document_type_id: str, tenant_id: str):
        self._logger.info(f"Processing {document_id = } for {document_type_id = } for {tenant_id = }")

    def export_files_batch(
        self,
        id_: str,
        tenant_id: str,
        status: str,
        files: list[ProcessedFile],
        error_message: str | None,
    ):
        self._logger.info(f"Processing batch {id_} for tenant {tenant_id} with status {status}")
    
    def export_file(
        self,
        id_: str,
        tenant_id: str,
        status: str,
        purpose: str,
        metadata: dict | None,
        error_message: str | None,
    ):
        self._logger.info(f"Processing file {id_} for tenant {tenant_id} with status {status} and purpose {purpose}")
