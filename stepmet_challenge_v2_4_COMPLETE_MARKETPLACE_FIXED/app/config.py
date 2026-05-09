from __future__ import annotations

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App configuration loaded from environment variables.

    Keep names explicit so App Service 'Application settings' map 1:1.
    """

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "prod"
    apertus_mode: bool = True  # kept for compatibility with earlier screenshots

    # Optional: Azure OpenAI / Foundry via OpenAI Python SDK (AzureOpenAI)
    azure_openai_endpoint: str | None = None
    azure_openai_api_key: str | None = None
    azure_openai_api_version: str = "2024-10-21"
    azure_openai_deployment: str | None = None  # the deployed model name in Azure

    # Optional: OpenAI (public) key if you ever switch
    openai_api_key: str | None = None


settings = Settings()
