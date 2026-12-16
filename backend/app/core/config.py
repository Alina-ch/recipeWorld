"""Конфигурация приложения.

Настройки читаются из переменных окружения (или файла ``.env``)
с помощью ``pydantic-settings``. Пример переменных см. в ``.env.example``
в корне репозитория.
"""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Настройки приложения, загружаемые из окружения."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- Общие ---
    app_env: str = Field(default="development", description="Режим: development | production")
    app_name: str = Field(default="reciPie API", description="Название приложения")

    # --- База данных ---
    database_url: str = Field(
        default="postgresql+psycopg://recipe_user:change_me@localhost:5432/recipe_world",
        description="Строка подключения SQLAlchemy",
    )

    # --- JWT ---
    jwt_secret: str = Field(default="replace_with_a_long_random_secret", description="Секрет подписи JWT")
    jwt_algorithm: str = Field(default="HS256", description="Алгоритм подписи JWT")
    access_token_expire_minutes: int = Field(default=60, description="Время жизни access-токена, минуты")

    # --- CORS ---
    backend_cors_origins: str = Field(
        default="http://localhost:5173",
        description="Разрешённые источники CORS через запятую",
    )

    @property
    def cors_origins(self) -> list[str]:
        """Возвращает список источников CORS из строки, разделённой запятыми."""
        return [origin.strip() for origin in self.backend_cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    """Возвращает закэшированный экземпляр настроек."""
    return Settings()


settings = get_settings()
