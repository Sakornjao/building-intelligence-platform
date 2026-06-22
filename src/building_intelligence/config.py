from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Building Intelligence Platform"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"

    influxdb_url: str = "http://localhost:8086"
    influxdb_token: str = "dev-token"
    influxdb_org: str = "building-intelligence"
    influxdb_bucket: str = "sensor-data"

    postgres_dsn: str = "postgresql+psycopg://postgres:postgres@localhost:5432/building_intelligence"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    @field_validator("api_v1_prefix")
    @classmethod
    def validate_api_prefix(cls, value: str) -> str:
        if not value.startswith("/"):
            raise ValueError("API_V1_PREFIX must start with '/', for example /api/v1")
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
