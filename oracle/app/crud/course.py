from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.course import Course


def create_course(session: Session, title: str, code: str, credits: int, department_id: int) -> Course:
    new_course = Course(title=title, code=code, credits=credits, department_id=department_id)
    session.add(new_course)
    session.flush()
    return new_course

def get_course_by_id(session: Session, course_id: int) -> Course | None:
    return session.get(Course, course_id)

def get_all_courses(session: Session) -> list[Course]:
    return session.execute(select(Course)).scalars().all()

def update_course_by_id(session: Session, course_id: int, *, title: str | None = None, code: str | None = None, credits: int | None = None, department_id: int | None = None) -> Course | None:
    course = session.get(Course, course_id)
    if course is None:
        return None
    
    if title is not None:
        course.title = title
    
    if code is not None:
        course.code = code
    
    if credits is not None:
        course.credits = credits
    if department_id is not None:
        course.department_id = department_id
    session.flush()
    return course

def delete_course_by_id(session: Session, course_id: int) -> bool:
    course = session.get(Course, course_id)
    if course is None:
        return False
    
    session.delete(course)
    session.flush()
    return True