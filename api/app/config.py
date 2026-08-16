from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=(".env", "../.env"),
        env_file_encoding="utf-8",
        extra="ignore",
    )

    api_version: str = "0.1.0"
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    secret_key: str = "change-me-in-development"
    access_token_expire_minutes: int = 1440
    database_url: str = "postgresql+psycopg://profilyx:profilyx@localhost:5432/profilyx"
    cors_origins: str = "http://localhost:3000"
    cv_storage_dir: str = "./storage/cvs"
    cv_max_bytes: int = 5 * 1024 * 1024

    @property
    def cors_origin_list(self) -> list[str]:
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]

    @property
    def storage_path(self) -> Path:
        path = Path(self.cv_storage_dir)
        if not path.is_absolute():
            path = Path(__file__).resolve().parents[1] / path
        return path


@lru_cache
def get_settings() -> Settings:
    return Settings()
