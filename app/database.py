"""Подключение к базе данных и фабрика сессий."""

from __future__ import annotations

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.models import Base

DEFAULT_DATABASE_URL = "sqlite:///students.db"


def create_db_engine(
    url: str = DEFAULT_DATABASE_URL, echo: bool = False
) -> Engine:
    """Создаёт движок SQLAlchemy для указанного URL."""
    connect_args = {"check_same_thread": False} if url.startswith("sqlite") else {}
    return create_engine(url, echo=echo, connect_args=connect_args)


def create_session_factory(engine: Engine) -> sessionmaker[Session]:
    """Возвращает фабрику сессий для движка."""
    return sessionmaker(bind=engine, expire_on_commit=False, class_=Session)


def init_database(engine: Engine) -> None:
    """Создаёт таблицы по метаданным моделей (без миграций)."""
    Base.metadata.create_all(engine)
