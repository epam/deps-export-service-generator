from typing import Self

from pydantic import Field, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

__all__ = ["AuthenticationSettings", "ServiceInfoSettings"]


class AuthenticationSettings(BaseSettings):
    model_config = SettingsConfigDict(populate_by_name=True)

    enabled: bool = Field(default=False, validation_alias="AUTH_ENABLED")
    verify_ssl: bool = Field(default=True, validation_alias="AUTH_VERIFY_SSL")
    certs_endpoint: str | None = Field(default=None, validation_alias="AUTH_CERTS_ENDPOINT")
    encryption_algorithm: str = Field(default="RS256", validation_alias="AUTH_ENCRYPTION_ALGORITHM")
    api_key: str | None = Field(default=None, validation_alias="API_KEY")

    @model_validator(mode="after")
    def validate_certs_endpoint_and_key(self) -> Self:
        if self.enabled and (self.certs_endpoint is None and self.api_key is None):
            raise ValueError(
                "Please provide OAUTH certificates endpoint via `AUTH_CERTS_ENDPOINT` "
                + "or provide auth key via `API_KEY`",
            )
        return self


class ServiceInfoSettings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SERVICE_INFO_")

    tag: str = ""
    date: str = ""
    hash: str = ""