"""Запросы с JOIN для отчётов."""

from __future__ import annotations

from typing import List, Tuple

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Group, Student


def students_with_groups(session: Session) -> List[Tuple[int, str, str]]:
    """INNER JOIN: (id студента, ФИО, название группы)."""
    statement = (
        select(Student.id, Student.full_name, Group.name)
        .join(Group, Student.group_id == Group.id)
        .order_by(Group.name, Student.full_name)
    )
    return list(session.execute(statement).all())


def students_count_by_group(session: Session) -> List[Tuple[str, int]]:
    """LEFT JOIN + GROUP BY: количество студентов в каждой группе.

    Пустые группы тоже попадают в результат со значением 0.
    """
    statement = (
        select(Group.name, func.count(Student.id))
        .outerjoin(Student, Student.group_id == Group.id)
        .group_by(Group.id)
        .order_by(Group.name)
    )
    return list(session.execute(statement).all())
