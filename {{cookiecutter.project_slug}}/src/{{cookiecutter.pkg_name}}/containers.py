from typing import Any, Dict, Optional, Type, Union

from dependency_injector import containers, providers, resources
from deps_asb import ASBClient, ASBConsumer, ASBProducer
from deps_kafka import KafkaClient, KafkaConsumer, KafkaProducer
from {{ cookiecutter.pkg_name }}.application import {{ cookiecutter.class_name }}
from deps_message_flow import MessagingDriverEnum
from deps_message_flow.commands.producer import CommandProducer
from deps_message_flow.events.publisher import DomainEventPublisher
from deps_message_flow.messaging.consumer import IMessageConsumer
from deps_message_flow.messaging.producer import IMessageProducer
from deps_rabbitmq import RabbitMQClient, RabbitMQConsumer, RabbitMQProducer

from {{ cookiecutter.pkg_name }}.constants import PROJECT_NAME
{% if cookiecutter.add_metadata or cookiecutter.add_extracted_data or cookiecutter.add_filestorage or cookiecutter.add_unified_data or cookiecutter.add_parsing %}
from {{ cookiecutter.pkg_name }}.infrastructure.proxies import (
    {% if cookiecutter.add_metadata %}DocumentProxy, IDocumentProxy,{% endif %}
    {% if cookiecutter.add_extracted_data %}ExtractionProxy, IExtractionProxy,{% endif %}
    {% if cookiecutter.add_filestorage %}FileStorageProxy, IFileStorageProxy,{% endif %}
    {% if cookiecutter.add_unified_data %}UnifierProxy, IUnifierProxy,{% endif %}
    {% if cookiecutter.add_parsing %}ParsingProxy, IParsingProxy,{% endif %}
)
{% endif %}
from {{ cookiecutter.pkg_name }}.messaging.dispatcher import make_message_dispatcher
from {{ cookiecutter.pkg_name }}.messaging.get_token import get_current_user_tenant

MessagingClient = Union[ASBClient, KafkaClient, RabbitMQClient]


class MessageBrokerResource(resources.Resource):
    def init(
        self,
        driver_type: str,
        expected_driver: str,
        client: Type[MessagingClient],
        message_connection_string: str,
        **kwargs: Dict[str, Any],
    ) -> Optional[MessagingClient]:
        return client(message_connection_string, **kwargs) if driver_type == expected_driver else None

    def shutdown(self, resource: Optional[MessagingClient]) -> None:
        if resource:
            resource.close()


class MessageBrokers(containers.DeclarativeContainer):
    config = providers.Configuration()
    messaging_driver_settings = providers.Dependency(instance_of=object)

    broker_client: providers.Provider[MessagingClient] = providers.Selector(
        config.messaging_driver,
        asb=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.ASB.value,
            expected_driver=config.messaging_driver,
            client=ASBClient,
            message_connection_string=config.message_broker_connection_string,
            asb_settings=messaging_driver_settings,
        ),
        kafka=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.KAFKA.value,
            expected_driver=config.messaging_driver,
            client=KafkaClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
        rabbitmq=providers.Resource(
            MessageBrokerResource,
            driver_type=MessagingDriverEnum.RABBITMQ.value,
            expected_driver=config.messaging_driver,
            client=RabbitMQClient,
            message_connection_string=config.message_broker_connection_string,
            settings=messaging_driver_settings,
        ),
    )


class Messaging(containers.DeclarativeContainer):
    config = providers.Configuration()
    message_brokers = providers.DependenciesContainer()

    producer: providers.Provider[IMessageProducer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBProducer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
        ),
        kafka=providers.Singleton(
            KafkaProducer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQProducer,
            client=message_brokers.broker_client,
        ),
    )
    consumer: providers.Provider[IMessageConsumer] = providers.Selector(
        config.messaging_driver,
        asb=providers.Singleton(
            ASBConsumer,
            client=message_brokers.broker_client,
            topic_name=config.messaging_driver_settings.topic_name,
            custom_subscription_name=PROJECT_NAME,
        ),
        kafka=providers.Singleton(
            KafkaConsumer,
            client=message_brokers.broker_client,
        ),
        rabbitmq=providers.Singleton(
            RabbitMQConsumer,
            client=message_brokers.broker_client,
        ),
    )


class ExternalServices(containers.DeclarativeContainer):
    config = providers.Configuration()

    {% if cookiecutter.add_metadata %}
    document_proxy: providers.Provider[IDocumentProxy] = providers.Singleton(
        DocumentProxy,
        base_url=config.document_url,
        api_key=config.authentication.api_key,
        timeout=config.timeout,
        verify_ssl=config.authentication.verify_ssl,
    )
    {% endif %}
    {% if cookiecutter.add_extracted_data %}
    extraction_proxy: providers.Provider[IExtractionProxy] = providers.Singleton(
        ExtractionProxy,
        base_url=config.extraction_url,
        api_key=config.authentication.api_key,
        timeout=config.timeout,
        verify_ssl=config.authentication.verify_ssl,
    )
    {% endif %}
    {% if cookiecutter.add_filestorage %}
    file_storage_proxy: providers.Provider[IFileStorageProxy] = providers.Singleton(
        FileStorageProxy,
        base_url=config.file_storage_url,
        api_key=config.authentication.api_key,
        timeout=config.timeout,
        verify_ssl=config.authentication.verify_ssl,
    )
    {% endif %}
    {% if cookiecutter.add_unified_data %}
    unifier_proxy: providers.Provider[IUnifierProxy] = providers.Singleton(
        UnifierProxy,
        base_url=config.unifier_url,
        api_key=config.authentication.api_key,
        timeout=config.timeout,
        verify_ssl=config.authentication.verify_ssl,
    )
    {% endif %}
    {% if cookiecutter.add_parsing %}
    parsing_proxy: providers.Provider[IParsingProxy] = providers.Singleton(
        ParsingProxy,
        base_url=config.parsing_url,
        api_key=config.authentication.api_key,
        timeout=config.timeout,
        verify_ssl=config.authentication.verify_ssl,
    )
    {% endif %}


class Containers(containers.DeclarativeContainer):
    config = providers.Configuration()
    messaging_driver_settings = providers.Dependency(instance_of=object)
    current_user_tenant = providers.Callable(get_current_user_tenant)

    message_brokers: providers.Container[MessageBrokers] = providers.Container(
        MessageBrokers,
        config=config,
        messaging_driver_settings=messaging_driver_settings,
    )

    messaging: providers.Container[Messaging] = providers.Container(
        Messaging,
        config=config,
        message_brokers=message_brokers,
    )

    command_producer: providers.Singleton[CommandProducer] = providers.Singleton(
        CommandProducer,
        messaging.producer,
    )

    domain_event_publisher: providers.Singleton[DomainEventPublisher] = providers.Singleton(
        DomainEventPublisher,
        messaging.producer,
    )

    message_dispatcher: providers.Singleton[IMessageConsumer] = providers.Singleton(
        make_message_dispatcher,
        messaging.consumer,
        messaging.producer,
    )

    external_services: providers.Container[ExternalServices] = providers.Container(
        ExternalServices,
        config=config,
    )
    application: providers.Singleton[{{ cookiecutter.class_name }}] = providers.Singleton({{ cookiecutter.class_name }})
