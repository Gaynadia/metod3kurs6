"""Тесты базы данных (задание 10 повышенной сложности)."""

import unittest

from sqlalchemy import create_engine
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import sessionmaker

from app.database import init_database
from app.queries import students_count_by_group, students_with_groups
from app.repository import StudentRepository
from app.seed import seed_database


class DatabaseTestCase(unittest.TestCase):
    """Общая настройка in-memory базы для каждого теста."""

    def setUp(self):
        self.engine = create_engine(
            "sqlite:///:memory:",
            connect_args={"check_same_thread": False},
        )
        init_database(self.engine)
        self.session_factory = sessionmaker(
            bind=self.engine, expire_on_commit=False
        )
        self.session = self.session_factory()
        self.repository = StudentRepository(self.session)

    def tearDown(self):
        self.session.close()
        self.engine.dispose()

    def test_insert_and_read_student(self):
        group = self.repository.add_group("ИВТ-21")
        student = self.repository.add_student(
            "Иванов Иван", 20, group, "ivanov@example.com"
        )
        self.session.commit()

        found = self.repository.get_student(student.id)
        self.assertIsNotNone(found)
        self.assertEqual(found.full_name, "Иванов Иван")
        self.assertEqual(found.email, "ivanov@example.com")
        self.assertEqual(found.group.name, "ИВТ-21")

    def test_seed_adds_data_only_once(self):
        self.assertTrue(seed_database(self.session))
        self.assertFalse(seed_database(self.session))
        self.assertEqual(len(self.repository.list_students()), 5)

    def test_inner_join_returns_group_names(self):
        seed_database(self.session)
        rows = students_with_groups(self.session)

        self.assertEqual(len(rows), 5)
        groups = {row[2] for row in rows}
        self.assertIn("ИПМКН-3", groups)
        self.assertIn("ИВТ-21", groups)

    def test_left_join_counts_empty_group(self):
        seed_database(self.session)
        counts = dict(students_count_by_group(self.session))

        self.assertEqual(counts["ИПМКН-3"], 2)
        self.assertEqual(counts["ИВТ-21"], 2)
        self.assertEqual(counts["ПМИ-22"], 1)
        self.assertEqual(counts["ФИЗ-23"], 0)

    def test_update_student(self):
        group = self.repository.add_group("ПМИ-22")
        student = self.repository.add_student("Петров Пётр", 19, group)
        self.session.commit()

        student.age = 20
        student.email = "petrov@example.com"
        self.session.commit()

        updated = self.repository.get_student(student.id)
        self.assertEqual(updated.age, 20)
        self.assertEqual(updated.email, "petrov@example.com")

    def test_delete_student(self):
        group = self.repository.add_group("Группа")
        student = self.repository.add_student("Тестов Тест", 19, group)
        self.session.commit()

        self.assertTrue(self.repository.delete_student(student.id))
        self.session.commit()
        self.assertIsNone(self.repository.get_student(student.id))

    def test_delete_missing_student_returns_false(self):
        self.assertFalse(self.repository.delete_student(9999))

    def test_group_name_is_unique(self):
        self.repository.add_group("Дубликат")
        self.session.commit()

        with self.assertRaises(IntegrityError):
            self.repository.add_group("Дубликат")
            self.session.commit()


if __name__ == "__main__":
    unittest.main()
