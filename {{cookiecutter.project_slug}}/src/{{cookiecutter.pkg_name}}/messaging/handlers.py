import logging

from dependency_injector.wiring import Provide, inject
from deps_message_flow.commands.consumer.command_message import CommandMessage
from deps_message_flow.events.subscriber.domain_event_envelope import DomainEventEnvelope

from {{ cookiecutter.pkg_name }}.application import {{ cookiecutter.class_name }}
from {{ cookiecutter.pkg_name }}.containers import Containers

from .events import BatchProcessed, DocumentProcessingResult, FileProcessed

__all__ = ["document_processed_handler", "test_command_handler", "batch_processed_handler", "file_processed_handler"]

logger = logging.getLogger(__name__)


@inject
def document_processed_handler(
    dee: DomainEventEnvelope[DocumentProcessingResult],
    export_service: {{ cookiecutter.class_name }} = Provide[Containers.application],
    tenant_id: str = Provide[Containers.current_user_tenant],
) -> None:
    if dee.event.processing_result == DocumentProcessingResult.COMPLETED:
        export_service.export_document(
            document_id=dee.event.document_id,
            document_type_id=dee.event.document_type_code,
            tenant_id=tenant_id,
        )


def test_command_handler(command_message: CommandMessage):
    pass


@inject
def batch_processed_handler(
    dee: DomainEventEnvelope[BatchProcessed],
    export_service: {{ cookiecutter.class_name }} = Provide[Containers.application],
    tenant_id: str = Provide[Containers.current_user_tenant],
) -> None:
    event = dee.event
    export_service.export_files_batch(
        id_=event.id,
        tenant_id=tenant_id,
        status=event.status,
        files=event.files,
        error_message=event.error_message,
    )

@inject
def file_processed_handler(
    dee: DomainEventEnvelope[FileProcessed],
    export_service: {{ cookiecutter.class_name }} = Provide[Containers.application],
    tenant_id: str = Provide[Containers.current_user_tenant],
) -> None:
    event = dee.event
    export_service.export_file(
        id_=event.id,
        tenant_id=tenant_id,
        status=event.status,
        purpose=event.purpose,
        metadata=event.metadata,
        error_message=event.error_message,
    )