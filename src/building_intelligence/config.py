from functools import lru_cache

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


@lru_cache
def get_settings() -> Settings:
    return Settings()
