from sqlalchemy import Identity, String
from sqlalchemy.orm import Mapped, mapped_column,relationship
from typing import TYPE_CHECKING, List
from app.database import Base


if TYPE_CHECKING:
    from app.models.student import Student
    from app.models.course import Course


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(Identity(start=1), primary_key=True)
    name: Mapped[str] = mapped_column(String(80), unique=True)
    code: Mapped[str] = mapped_column(String(10), unique=True)
    students: Mapped[List["Student"]] = relationship(
        back_populates="department",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise_on_sql",
        )
    courses: Mapped[List["Course"]] = relationship(
        back_populates="department",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="raise_on_sql",
    )


    def __repr__(self) -> str:
        return f"<Department(id={self.id}, name='{self.name}', code='{self.code}')>"

