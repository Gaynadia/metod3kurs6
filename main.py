"""Демонстрационная программа лабораторной работы № 7 (вариант 10)."""

from app.database import (
    create_db_engine,
    create_session_factory,
    init_database,
)
from app.queries import students_count_by_group, students_with_groups
from app.repository import StudentRepository
from app.seed import seed_database


def main() -> None:
    engine = create_db_engine()
    init_database(engine)
    session_factory = create_session_factory(engine)

    with session_factory() as session:
        if seed_database(session):
            print("Демонстрационные данные добавлены.")
        else:
            print("База уже содержит данные, seed пропущен.")

        repository = StudentRepository(session)

        print("\n[1] Студенты через ORM:")
        for student in repository.list_students():
            print(
                f"  {student.id:>2}. {student.full_name:<22} "
                f"{student.age:>2} лет  {student.group.name}"
            )

        # Задание 2: вставка данных в таблицу.
        if not any(
            student.full_name == "Новиков Павел"
            for student in repository.list_students()
        ):
            group = next(
                item
                for item in repository.list_groups()
                if item.name == "ИПМКН-3"
            )
            repository.add_student(
                "Новиков Павел", 18, group, "pavel@example.com"
            )
            repository.commit()
            print("\n[2] Добавлен студент: Новиков Павел (ИПМКН-3)")

        print("\n[3] INNER JOIN студентов и групп:")
        print(f"  {'ID':>3} | {'ФИО':<22} | Группа")
        print("  " + "-" * 46)
        for student_id, full_name, group_name in students_with_groups(session):
            print(f"  {student_id:>3} | {full_name:<22} | {group_name}")

        print("\n[4] LEFT JOIN: количество студентов по группам:")
        for group_name, count in students_count_by_group(session):
            print(f"  {group_name:<10} {count}")

    print("\nГотово.")


if __name__ == "__main__":
    main()
