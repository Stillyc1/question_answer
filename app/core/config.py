from pydantic import BaseModel, PostgresDsn, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class RunConfig(BaseModel):
    """Настройки для запуска."""
    host: str = "127.0.0.1"
    port: int = 8000


class ApiPrefix(BaseModel):
    """Настройки для префиксов."""
    prefix: str = "/api"
    questions: str = "/questions"
    answers: str = "/answers"


class DataBaseConfig(BaseModel):
    """Настройки базы данных."""
    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 20
    max_overflow: int = 10

    naming_convention: dict[str, str] = {
        "ix": "ix_%(column_0_label)s",
        "uq": "uq_%(table_name)s_%(column_0_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }

    @field_validator("url", mode="before")
    @classmethod
    def check_asyncpg(cls, v: str | PostgresDsn) -> str | PostgresDsn:
        if isinstance(v, str) and not v.startswith("postgresql+asyncpg://"):
            raise ValueError("DB URL must use 'postgresql+asyncpg://' for async connections")
        return v


class Settings(BaseSettings):
    """Общая конфигурация настроек."""
    model_config = SettingsConfigDict(
        env_file=(
            ".env-sample",
            ".env"
        ),
        case_sensitive=False,
        env_nested_delimiter="__",
        env_prefix="QA__",
        extra="ignore",
    )
    run: RunConfig = RunConfig()
    api: ApiPrefix = ApiPrefix()
    db: DataBaseConfig


settings: Settings = Settings()
