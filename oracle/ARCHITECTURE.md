# Course Management: SQLAlchemy + Oracle Practice

A small CRUD project with four tables. The architecture is simple, but each part has one job, so you can grow it later without rewriting it.

## 1. Scenario

A university wants to store its departments, students and courses, and record which student takes which course.

- A **department** has many students and many courses.
- A **student** belongs to one department.
- A **course** belongs to one department.
- A student can take many courses, and a course can have many students. An **enrollment** records each pair.

## 2. Database design

```mermaid
erDiagram
    DEPARTMENTS ||--o{ STUDENTS : has
    DEPARTMENTS ||--o{ COURSES : offers
    STUDENTS ||--o{ ENROLLMENTS : makes
    COURSES ||--o{ ENROLLMENTS : receives
```

**departments**

| Column | SQLAlchemy type | Rules |
|---|---|---|
| id | Integer | Primary key, `Identity()` |
| code | String(10) | Required, unique, for example `CSE` |
| name | String(100) | Required |

**students**

| Column | SQLAlchemy type | Rules |
|---|---|---|
| id | Integer | Primary key, `Identity()` |
| name | String(100) | Required |
| email | String(255) | Required, unique |
| department_id | Integer | Required, foreign key to `departments.id` |

**courses**

| Column | SQLAlchemy type | Rules |
|---|---|---|
| id | Integer | Primary key, `Identity()` |
| code | String(20) | Required, unique, for example `CSE-301` |
| title | String(200) | Required |
| credits | Integer | Required |
| department_id | Integer | Required, foreign key to `departments.id` |

**enrollments**

| Column | SQLAlchemy type | Rules |
|---|---|---|
| id | Integer | Primary key, `Identity()` |
| student_id | Integer | Required, foreign key to `students.id` |
| course_id | Integer | Required, foreign key to `courses.id` |

Add a unique constraint on `(student_id, course_id)`, so a student cannot enroll in the same course twice.

## 3. Folder structure

```text
oracle/
├── ARCHITECTURE.md
├── requirements.txt
├── .env                    # Database credentials, never commit this
├── .gitignore              # Must include .env and .venv/
├── main.py                 # Runs the CRUD examples
└── app/
    ├── __init__.py
    ├── config.py           # Reads settings from .env
    ├── database.py         # Engine, session factory and Base
    ├── models/
    │   ├── __init__.py     # Imports all four models
    │   ├── department.py
    │   ├── student.py
    │   ├── course.py
    │   └── enrollment.py
    └── crud/
        ├── __init__.py
        ├── department.py
        ├── student.py
        ├── course.py
        └── enrollment.py
```

The code in your existing `engine.py` belongs in `app/database.py`.

`requirements.txt`:

```text
sqlalchemy>=2.0
oracledb
python-dotenv
```

## 4. Architecture

```mermaid
flowchart TD
    A["main.py: opens a session, calls CRUD functions"] --> B["crud/: queries"]
    B --> C["models/: tables and relationships"]
    C --> D["database.py: engine and session"]
    D --> E[("Oracle")]
```

| Part | Its job | It should not |
|---|---|---|
| `main.py` | Open the session, call CRUD functions, print results | Contain queries |
| `crud/` | Create, read, update and delete rows | Open sessions or call `commit()` |
| `models/` | Describe tables and relationships | Contain queries |
| `database.py` | Create the engine and session factory | Know about students or courses |

**The one rule to remember:** CRUD functions receive a session and never commit. The caller commits. This lets you combine several CRUD functions so that they all succeed or all fail together.

## 5. Oracle setup

In Oracle, a schema belongs to a user. Create a user for this project instead of working as `SYSTEM`.

Open a SQL prompt in your container and enter the SYS password:

```bash
docker exec -it oracledb sqlplus sys@localhost:1521/FREEPDB1 as sysdba
```

Then run this, with your own password:

```sql
CREATE USER course_app IDENTIFIED BY "your_password"
  DEFAULT TABLESPACE users QUOTA UNLIMITED ON users;
GRANT CREATE SESSION, CREATE TABLE, CREATE SEQUENCE TO course_app;
```

`.env`:

```dotenv
DB_USER=course_app
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=1521
DB_SERVICE=FREEPDB1
```

## 6. Code patterns

These examples cover the setup and `Department`. Write the other three entities yourself in the same way.

**`app/database.py`**

```python
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

from app import config

url = URL.create(
    "oracle+oracledb",
    username=config.DB_USER,
    password=config.DB_PASSWORD,
    host=config.DB_HOST,
    port=config.DB_PORT,  # must be an int
    query={"service_name": config.DB_SERVICE},
)

engine = create_engine(url, echo=True)  # echo prints the SQL, useful for learning
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass
```

**`app/models/department.py`**

```python
from sqlalchemy import Identity, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(Identity(), primary_key=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    name: Mapped[str] = mapped_column(String(100))

    # Add these when you write the Student and Course models:
    # students: Mapped[list["Student"]] = relationship(back_populates="department")
    # courses: Mapped[list["Course"]] = relationship(back_populates="department")
```

**`app/crud/department.py`**

```python
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Department


def create_department(session: Session, code: str, name: str) -> Department:
    department = Department(code=code, name=name)
    session.add(department)
    session.flush()  # sends the INSERT, so department.id is available
    return department


def get_department(session: Session, department_id: int) -> Department | None:
    return session.get(Department, department_id)


def list_departments(session: Session) -> list[Department]:
    return list(session.scalars(select(Department).order_by(Department.code)))


# Write these yourself:
# update_department(session, department_id, name)
# delete_department(session, department_id)
```

**`main.py`**

```python
from app.crud.department import create_department, list_departments
from app.database import Base, SessionLocal, engine
import app.models  # registers the models, so create_all can see them

Base.metadata.create_all(engine)

# begin() commits at the end, or rolls back if there is an error
with SessionLocal.begin() as session:
    create_department(session, code="CSE", name="Computer Science")

with SessionLocal() as session:
    for department in list_departments(session):
        print(department.id, department.code, department.name)
```

Running this twice raises an `IntegrityError`, because the code `CSE` is unique. Handling that is part of step 2.

## 7. Differences from PostgreSQL

| Topic | In Oracle |
|---|---|
| Auto-increment ids | You must write `Identity()`. PostgreSQL did this for you |
| Strings | `String` needs a length, such as `String(100)` |
| Empty strings | Oracle stores `''` as `NULL`, so an empty string fails in a required column |
| Database name | You connect to a service name, here `FREEPDB1` |

## 8. Practice steps

**Step 1: Connect**
- [ ] Create the `course_app` user.
- [ ] Write `config.py` and `database.py`.
- [ ] Run `SELECT 1 FROM dual` through SQLAlchemy.

**Step 2: Department CRUD**
- [ ] Write the model and create the table.
- [ ] Finish all five functions: create, get, list, update, delete.
- [ ] Catch `IntegrityError` for a duplicate code, and print a clear message.

**Step 3: Students and courses**
- [ ] Write both models, with foreign keys and `relationship()`.
- [ ] Write their CRUD functions.
- [ ] Print `student.department.name` and loop over `department.students`.
- [ ] Try to delete a department that has students. Read the error and decide how to handle it.

**Step 4: Enrollments**
- [ ] Enroll a student in a course.
- [ ] Check that enrolling twice fails.
- [ ] Delete an enrollment.

**Step 5: Queries**
- [ ] All students in the `CSE` department.
- [ ] Students whose name contains some text.
- [ ] All courses taken by one student, using a join.
- [ ] The number of students in each department, using `func.count()` and `group_by()`.
- [ ] Students sorted by name, five per page, using `limit()` and `offset()`.

## 9. How to grow it later

Skip this section for now. Add one item at a time, when you need it.

| When you need | Add |
|---|---|
| To change a table without dropping it | Alembic migrations, replacing `create_all()` |
| Rules such as "at most 18 credits" | A `services/` folder between `main.py` and `crud/` |
| To use it over HTTP | An `api/` folder with FastAPI, replacing `main.py` |
| To validate input | A `schemas/` folder with Pydantic |
| Confidence when changing code | A `tests/` folder with pytest |
| More features | New tables, such as instructors, semesters and prerequisites |

Your `models/` and `crud/` code can stay as it is for most of these, because each part has only one job.
