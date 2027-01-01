from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.enrollment import Enrollment

def create_enrollment(session: Session, student_id: int, course_id: int)-> Enrollment:
    new_enrollment = Enrollment(student_id = student_id, course_id = course_id)
    session.add(new_enrollment)
    session.flush()
    return new_enrollment

def get_enrollment_by_student_id(session: Session, student_id: int)-> list[Enrollment]:
    stmt = select(Enrollment).where(Enrollment.student_id == student_id)
    return session.execute(stmt).scalars().all()

def get_enrollment_by_course_id(session: Session, course_id: int)-> list[Enrollment]:
    stmt = select(Enrollment).where(Enrollment.course_id == course_id)
    return session.execute(stmt).scalars().all()

def delete_enrollment_by_id(session: Session, enrollment_id: int) -> bool:
    enrollment = session.get(Enrollment, enrollment_id)
    if enrollment is None:
        return False

    session.delete(enrollment)
    session.flush()
    return True

def delete_enrollment_by_student_and_course(session: Session, student_id: int, course_id: int) -> bool:
    stmt = select(Enrollment).where(Enrollment.student_id == student_id, Enrollment.course_id == course_id)
    enrollment = session.execute(stmt).scalar_one_or_none()
    if enrollment is None:
        return False

    session.delete(enrollment)
    session.flush()
    return True

def update_enrollment_info(session: Session, enrollment_id: int, *, student_id: int | None = None, course_id: int | None = None) -> Enrollment | None:
    enrollment = session.get(Enrollment, enrollment_id)
    if enrollment is None:
        return None

    if student_id is not None:
        enrollment.student_id = student_id
    if course_id is not None:
        enrollment.course_id = course_id

    session.flush()
    return enrollment