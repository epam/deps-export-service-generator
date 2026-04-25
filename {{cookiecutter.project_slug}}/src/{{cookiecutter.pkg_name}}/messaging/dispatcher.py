import logging

from deps_message_flow.commands.consumer import CommandDispatcher, CommandHandlersBuilder
from deps_message_flow.events.subscriber import (
    DomainEventDispatcher,
    DomainEventHandlersBuilder,
)
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer

from {{ cookiecutter.pkg_name }}.constants import (
    BATCH_EXCHANGER,
    COMMANDS_QUEUE,
    COMMANDS_REPLIES_CHANNEL,
    DOCUMENTS_EXCHANGER,
    FILES_EXCHANGER,
    EVENTS_QUEUE,
)
from {{ cookiecutter.pkg_name }}.domain.commands import TestCommandReply

from .events import BatchProcessed, DocumentProcessed, FileProcessed

_logger = logging.getLogger(__name__)


def make_message_dispatcher(subscriber: IMessageConsumer, producer: IMessageProducer) -> IMessageConsumer:
    from {{ cookiecutter.pkg_name }}.messaging.handlers import (  # noqa: WPS433
        batch_processed_handler,
        document_processed_handler,
        test_command_handler,
        file_processed_handler,
    )

    events_handlers = (
        DomainEventHandlersBuilder.for_aggregate_type(DOCUMENTS_EXCHANGER)
        .on_event(DocumentProcessed, document_processed_handler)
        .and_for_aggregate_type(BATCH_EXCHANGER)
        .on_event(BatchProcessed, batch_processed_handler)
        .and_for_aggregate_type(FILES_EXCHANGER)
        .on_event(FileProcessed, file_processed_handler)
        .for_queue(EVENTS_QUEUE)
        .build()
    )

    commands_handlers = (
        CommandHandlersBuilder.from_channel(COMMANDS_REPLIES_CHANNEL)
        .on_message(TestCommandReply, test_command_handler)
        .for_queue(COMMANDS_QUEUE)
        .build()
    )

    ded = DomainEventDispatcher(events_handlers, subscriber)
    ded.initialize()

    cd = CommandDispatcher(commands_handlers, subscriber, producer)
    cd.initialize()

    _logger.info("Start consuming....")

    return subscriber
