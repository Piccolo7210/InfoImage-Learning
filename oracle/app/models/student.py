from sqlalchemy import String, Identity, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import TYPE_CHECKING, List
from app.database import Base

if TYPE_CHECKING:
    from app.models.department import Department
    from app.models.enrollment import Enrollment

class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(Identity(start=1), primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str]= mapped_column(String(120), unique=True)
    department_id: Mapped[int] = mapped_column(ForeignKey("departments.id", ondelete="CASCADE"))
    department: Mapped["Department"] = relationship(
        back_populates="students",
        lazy= "joined",
    )
    enrollments: Mapped[List["Enrollment"]] = relationship(
        back_populates="student",
        cascade="all, delete-orphan",
        passive_deletes=True,
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Student(id={self.id}, name='{self.name}', email='{self.email}', department_id={self.department_id})>"