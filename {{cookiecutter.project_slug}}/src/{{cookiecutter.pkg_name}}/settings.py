from typing import Any

from deps_asb import ASBSettings
from deps_kafka import KafkaSettings
from deps_message_flow import MessagingDriverEnum
from deps_rabbitmq import RabbitMQTLSSettings
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, ValidationInfo, field_validator

from {{ cookiecutter.pkg_name }}.extras.settings import AuthenticationSettings, ServiceInfoSettings


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        use_enum_values=True,
        populate_by_name=True,
    )

    env: str = "development"
    version: str = "1.0"

    logger_level: str = Field("INFO", validation_alias="LOG_LEVEL")
    timeout: int = 60

    info: ServiceInfoSettings = ServiceInfoSettings()
    authentication: AuthenticationSettings = AuthenticationSettings()

    messaging_driver: MessagingDriverEnum = MessagingDriverEnum.RABBITMQ
    messaging_driver_settings: Any = None
    message_broker_connection_string: str

    instrumentation_enabled: bool = False

    {% if cookiecutter.add_metadata %}document_url: str{% endif %}
    {% if cookiecutter.add_extracted_data %}extraction_url: str{% endif %}
    {% if cookiecutter.add_filestorage %}file_storage_url: str{% endif %}
    {% if cookiecutter.add_unified_data %}unifier_url: str{% endif %}
    {% if cookiecutter.add_parsing %}parsing_url: str{% endif %}

    @field_validator("messaging_driver_settings")
    @classmethod
    def validate_messaging_driver_settings(cls, v: Any, info: ValidationInfo) -> Any:
        messaging_driver = info.data.get("messaging_driver")
        if not messaging_driver:
            raise ValueError("Invalid messaging driver")

        driver = MessagingDriverEnum(messaging_driver)
        if driver == MessagingDriverEnum.ASB:
            return ASBSettings()
        elif driver == MessagingDriverEnum.KAFKA:
            return KafkaSettings()
        elif driver == MessagingDriverEnum.RABBITMQ:
            return RabbitMQTLSSettings().model_dump()

        raise ValueError(f"Driver {driver} is not implemented")
