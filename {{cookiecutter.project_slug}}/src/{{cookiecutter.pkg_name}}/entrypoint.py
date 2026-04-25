import logging

from {{ cookiecutter.pkg_name }} import messaging
from {{ cookiecutter.pkg_name }}.containers import Containers
from {{ cookiecutter.pkg_name }}.infrastructure.access_management import user
from {{ cookiecutter.pkg_name }}.settings import Settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def init_containers(settings: Settings) -> Containers:
    containers = Containers(messaging_driver_settings=settings.messaging_driver_settings)
    containers.config.from_pydantic(settings)
    containers.init_resources()
    containers.wire(
        packages=[messaging],
    )

    containers.message_brokers.broker_client().user_context = user

    return containers


def run_message_dispatcher() -> None:
    settings = Settings()
    containers: Containers = init_containers(settings)
    _base_service_init(containers)

    dispatcher = containers.message_dispatcher()
    dispatcher.start_consuming()


def _base_service_init(containers: Containers) -> None:
    if containers.config.instrumentation_enabled():
        logger.info("Instrumentation enabled.")
        from deps_observability_instrumentation import (  # noqa: WPS433
            instrument_messaging,
            setup_instrumentation,
        )

        setup_instrumentation()
        instrument_messaging(containers.messaging.producer(), containers.messaging.consumer())
