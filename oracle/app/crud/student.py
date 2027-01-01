from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.student import Student

def create_student(session: Session, name: str, email: str, department_id:str) -> Student:
    new_student = Student(name= name, email = email, department_id = department_id)
    session.add(new_student)
    session.flush()
    return new_student

def get_student_by_id(session: Session, student_id: int) -> Student | None:
    return session.get(Student, student_id)

def update_student_by_id(session: Session, student_id: int, *, name: str | None = None, email: str | None = None, department_id: int | None = None) -> Student | None:
    student = session.get(Student, student_id)
    if student is None:
        return None
    
    if name is not None:
        student.name = name
    if email is not None:
        student.email = email
    if department_id is not None:
        student.department_id = department_id
    session.flush()
    return student

def delete_student_by_id(session: Session, student_id: int) -> bool:
    student = session.get(Student, student_id)
    if student is None:
        return False
    session.delete(student)
    session.flush()
    return True

def get_all_students(session: Session) -> list[Student]:
    return session.execute(select(Student)).scalars().all()
