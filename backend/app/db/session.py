"""Подключение к базе данных.

Здесь создаются движок SQLAlchemy, фабрика сессий и базовый класс
для декларативных ORM-моделей.
"""

from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

# Движок SQLAlchemy. pool_pre_ping помогает переживать разрывы соединений.
engine = create_engine(settings.database_url, pool_pre_ping=True, future=True)

# Фабрика сессий.
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False, future=True)


class Base(DeclarativeBase):
    """Базовый класс для всех ORM-моделей проекта."""


def get_db() -> Generator[Session, None, None]:
    """FastAPI-зависимость: выдаёт сессию БД и закрывает её после запроса."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
