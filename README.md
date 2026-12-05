# Лабораторная работа № 7. Работа с различными СУБД в Python

**Студент:** Мешавкин Алексей Владимирович
**Группа:** 221341
**Вариант:** 10
**Лабораторная работа:** № 7
**Дисциплина:** Методы и технологии программирования (часть 1)

## Задания варианта 10

| Пункт варианта | № в общем списке | Задание | Где реализовано |
|---|---|---|---|
| Средн.1 | 10 | Использовать SQLAlchemy для одной таблицы | `app/models.py`, `app/repository.py` |
| Средн.2 | 2 | Вставить данные в таблицу | `app/seed.py`, `main.py` |
| Средн.3 | 8 | Выполнить JOIN | `app/queries.py` |
| Повыш.1 | 10 | Unit-тесты базы данных | `tests/test_database.py` |
| Повыш.2 | 3 | Миграции Alembic | `migrations/` |

## Структура проекта

```text
lab7_var10/
├── app/
│   ├── database.py       # движок SQLAlchemy и фабрика сессий
│   ├── models.py         # ORM-модели Group и Student
│   ├── repository.py     # CRUD-операции
│   ├── queries.py        # INNER JOIN и LEFT JOIN
│   └── seed.py           # демонстрационные данные
├── migrations/           # миграции Alembic
│   └── versions/
│       ├── 0001_create_groups_and_students.py
│       └── 0002_add_email_to_students.py
├── tests/
│   └── test_database.py
├── alembic.ini
├── main.py
└── requirements.txt
```

## Модель данных

Используется SQLite и SQLAlchemy 2.0. Две связанные таблицы:

- `groups` — учебные группы (`id`, `name`);
- `students` — студенты (`id`, `full_name`, `age`, `email`, `group_id`).

Связь «один-ко-многим»: у группы много студентов. Внешний ключ
`students.group_id` ссылается на `groups.id`. Название группы уникально.

## Установка

```bash
pip install -r requirements.txt
```

## Создание базы и запуск

Применить миграции и заполнить базу демо-данными:

```bash
alembic upgrade head
python main.py
```

`python main.py` сам создаёт таблицы, если база отсутствует, но основной
способ — миграции Alembic. Файл базы `students.db` в репозиторий не попадает.

## Миграции Alembic

```bash
alembic current          # текущая ревизия
alembic history          # список миграций
alembic upgrade head     # применить все миграции
alembic downgrade -1     # откатить последнюю миграцию
```

В проекте две ревизии:

1. `0001` — создаёт таблицы `groups` и `students` с индексами и внешним ключом;
2. `0002` — добавляет колонку `email` в `students`.

## Тесты

```bash
python -m unittest discover -v
```

Тесты работают с базой SQLite в памяти, поэтому не трогают рабочий файл
`students.db`. Проверяются вставка и чтение, обновление, удаление,
уникальность названия группы, INNER JOIN и LEFT JOIN (включая пустую группу).

## Что демонстрирует `main.py`

1. Чтение всех студентов через ORM.
2. Вставку нового студента в таблицу.
3. INNER JOIN студентов и групп.
4. LEFT JOIN с подсчётом количества студентов по группам (пустая группа
   `ФИЗ-23` выводится с нулём).

## Git

- основная ветка — `main`;
- ветка разработки — `develop`;
- релиз отмечен тегом `v1.0.0`.
