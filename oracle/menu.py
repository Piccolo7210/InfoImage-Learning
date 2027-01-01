"""Interactive terminal menu for trying out the CRUD functions.

Run from the oracle/ folder:  .venv/bin/python menu.py
"""

from collections.abc import Callable
from dataclasses import dataclass, field

from sqlalchemy.exc import DBAPIError, SQLAlchemyError

from app.crud import course, department, enrollment, student
from app.database import SessionLocal, engine


@dataclass
class Field:
    """One value to ask for. The name must match the CRUD function's parameter."""

    name: str
    type: type = str
    required: bool = True


@dataclass
class Action:
    """One menu entry: a CRUD function and the values it needs."""

    label: str
    func: Callable
    fields: list[Field] = field(default_factory=list)
    warning: str | None = None  # if set, ask for confirmation first


MENUS: dict[str, list[Action]] = {
    "Departments": [
        Action("Create", department.create_department, [Field("name"), Field("code")]),
        Action("List all", department.get_all_departments),
        Action("Get by id", department.get_department_by_id, [Field("department_id", int)]),
        Action(
            "Update",
            department.update_department_by_id,
            [
                Field("department_id", int),
                Field("name", required=False),
                Field("code", required=False),
            ],
        ),
        Action(
            "Delete",
            department.delete_department_by_id,
            [Field("department_id", int)],
            warning="This also deletes its students, courses and their enrollments.",
        ),
    ],
    "Students": [
        Action(
            "Create",
            student.create_student,
            [Field("name"), Field("email"), Field("department_id", int)],
        ),
        Action("List all", student.get_all_students),
        Action("Get by id", student.get_student_by_id, [Field("student_id", int)]),
        Action(
            "Update",
            student.update_student_by_id,
            [
                Field("student_id", int),
                Field("name", required=False),
                Field("email", required=False),
                Field("department_id", int, required=False),
            ],
        ),
        Action(
            "Delete",
            student.delete_student_by_id,
            [Field("student_id", int)],
            warning="This also deletes the student's enrollments.",
        ),
    ],
    "Courses": [
        Action(
            "Create",
            course.create_course,
            [Field("title"), Field("code"), Field("credits", int), Field("department_id", int)],
        ),
        Action("List all", course.get_all_courses),
        Action("Get by id", course.get_course_by_id, [Field("course_id", int)]),
        Action(
            "Update",
            course.update_course_by_id,
            [
                Field("course_id", int),
                Field("title", required=False),
                Field("code", required=False),
                Field("credits", int, required=False),
                Field("department_id", int, required=False),
            ],
        ),
        Action(
            "Delete",
            course.delete_course_by_id,
            [Field("course_id", int)],
            warning="This also deletes the course's enrollments.",
        ),
    ],
    "Enrollments": [
        Action(
            "Enroll a student in a course",
            enrollment.create_enrollment,
            [Field("student_id", int), Field("course_id", int)],
        ),
        Action(
            "List by student",
            enrollment.get_enrollment_by_student_id,
            [Field("student_id", int)],
        ),
        Action(
            "List by course",
            enrollment.get_enrollment_by_course_id,
            [Field("course_id", int)],
        ),
        Action(
            "Update",
            enrollment.update_enrollment_info,
            [
                Field("enrollment_id", int),
                Field("student_id", int, required=False),
                Field("course_id", int, required=False),
            ],
        ),
        Action(
            "Delete by id",
            enrollment.delete_enrollment_by_id,
            [Field("enrollment_id", int)],
            warning="This deletes the enrollment.",
        ),
        Action(
            "Delete by student and course",
            enrollment.delete_enrollment_by_student_and_course,
            [Field("student_id", int), Field("course_id", int)],
            warning="This deletes the enrollment.",
        ),
    ],
}


def ask(item: Field) -> str | int | None:
    """Keep asking until the value is valid. Returns None if an optional value is skipped."""
    hint = "" if item.required else " (Enter to keep current)"
    while True:
        raw = input(f"  {item.name}{hint}: ").strip()
        if not raw:
            if not item.required:
                return None
            print("  A value is required. Press Ctrl+C to cancel.")
            continue
        try:
            return item.type(raw)
        except ValueError:
            print("  Please enter a whole number.")


def show(result: object) -> None:
    """Print whatever a CRUD function returned."""
    if result is None or result is False:
        print("  Not found.")
    elif result is True:
        print("  Deleted.")
    elif isinstance(result, (list, tuple)):
        for row in result:
            print(f"  {row}")
        print(f"  {len(result)} row(s)")
    else:
        print(f"  {result}")


def run(action: Action) -> None:
    """Ask for the values, then call the CRUD function in its own transaction."""
    values = {}
    for item in action.fields:
        value = ask(item)
        if value is not None:
            values[item.name] = value

    if action.warning:
        print(f"  {action.warning}")
        if input("  Continue? (y/N): ").strip().lower() != "y":
            print("  Cancelled.")
            return

    try:
        # begin() commits at the end, or rolls back if there is an error
        with SessionLocal.begin() as session:
            show(action.func(session, **values))
    except DBAPIError as error:  # includes IntegrityError
        print(f"  {type(error).__name__}, rolled back: {error.orig}")
    except SQLAlchemyError as error:
        print(f"  {type(error).__name__}, rolled back: {error}")


def entity_menu(title: str, actions: list[Action]) -> None:
    while True:
        print(f"\n--- {title} ---")
        for number, action in enumerate(actions, start=1):
            print(f"{number}. {action.label}")
        print("0. Back")

        choice = input("Choose: ").strip()
        if choice == "0":
            return
        if not choice.isdecimal() or int(choice) > len(actions):
            print("Invalid choice.")
            continue

        try:
            run(actions[int(choice) - 1])
        except KeyboardInterrupt:
            print("\n  Cancelled.")


def main() -> None:
    engine.echo = False  # start quiet, press s to see the SQL
    titles = list(MENUS)

    while True:
        print("\n=== Course Management ===")
        for number, title in enumerate(titles, start=1):
            print(f"{number}. {title}")
        print(f"s. Show SQL: {'on' if engine.echo else 'off'}")
        print("0. Exit")

        choice = input("Choose: ").strip().lower()
        if choice == "0":
            return
        if choice == "s":
            engine.echo = not engine.echo
        elif choice.isdecimal() and int(choice) <= len(titles):
            title = titles[int(choice) - 1]
            entity_menu(title, MENUS[title])
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
    print("Bye.")
