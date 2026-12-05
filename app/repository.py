"""Слой доступа к данным: CRUD-операции над группами и студентами."""

from __future__ import annotations

from typing import List, Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Group, Student


class StudentRepository:
    """Набор CRUD-операций, работающий через ORM-сессию."""

    def __init__(self, session: Session) -> None:
        self.session = session

    def add_group(self, name: str) -> Group:
        """Добавляет группу и возвращает её."""
        group = Group(name=name)
        self.session.add(group)
        self.session.flush()
        return group

    def add_student(
        self,
        full_name: str,
        age: int,
        group: Group,
        email: Optional[str] = None,
    ) -> Student:
        """Добавляет студента в указанную группу."""
        student = Student(
            full_name=full_name, age=age, group=group, email=email
        )
        self.session.add(student)
        self.session.flush()
        return student

    def get_student(self, student_id: int) -> Optional[Student]:
        """Возвращает студента по идентификатору или None."""
        return self.session.get(Student, student_id)

    def list_students(self) -> List[Student]:
        """Возвращает всех студентов, отсортированных по ФИО."""
        return list(
            self.session.scalars(select(Student).order_by(Student.full_name))
        )

    def list_groups(self) -> List[Group]:
        """Возвращает все группы, отсортированные по названию."""
        return list(
            self.session.scalars(select(Group).order_by(Group.name))
        )

    def delete_student(self, student_id: int) -> bool:
        """Удаляет студента. Возвращает True, если запись была найдена."""
        student = self.get_student(student_id)
        if student is None:
            return False
        self.session.delete(student)
        return True

    def commit(self) -> None:
        """Фиксирует изменения в базе."""
        self.session.commit()
