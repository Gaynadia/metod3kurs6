"""Заполнение базы демонстрационными данными."""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Group, Student


def seed_database(session: Session) -> bool:
    """Добавляет тестовые данные, если база пустая.

    Возвращает True, если данные были добавлены.
    """
    groups_count = session.scalar(select(func.count()).select_from(Group))
    if groups_count:
        return False

    groups = {
        "ИПМКН-3": Group(name="ИПМКН-3"),
        "ИВТ-21": Group(name="ИВТ-21"),
        "ПМИ-22": Group(name="ПМИ-22"),
        "ФИЗ-23": Group(name="ФИЗ-23"),
    }
    session.add_all(groups.values())
    session.flush()

    students = [
        Student(
            full_name="Мешавкин Алексей",
            age=20,
            group=groups["ИПМКН-3"],
            email="alex@example.com",
        ),
        Student(
            full_name="Иванова Мария",
            age=19,
            group=groups["ИПМКН-3"],
            email="maria@example.com",
        ),
        Student(
            full_name="Петров Сергей",
            age=21,
            group=groups["ИВТ-21"],
            email=None,
        ),
        Student(
            full_name="Смирнова Анна",
            age=20,
            group=groups["ПМИ-22"],
            email="anna@example.com",
        ),
        Student(
            full_name="Кузнецов Дмитрий",
            age=22,
            group=groups["ИВТ-21"],
            email="dmitry@example.com",
        ),
    ]
    session.add_all(students)
    session.commit()
    return True
