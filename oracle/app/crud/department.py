from sqlalchemy import select
from sqlalchemy.orm import Session
from app.models.department import Department

def create_department(session: Session, name: str, code: str)-> Department:
    new_department = Department(name=name, code=code)
    session.add(new_department)
    session.flush()
    return new_department

def get_department_by_id(session: Session, department_id: int) -> Department | None:
    return session.get(Department, department_id)

def update_department_by_id(session: Session, department_id: int, *, name: str | None = None, code: str | None = None) -> Department | None:
    
    department = session.get(Department, department_id)
    if department is None:
        return None
    
    if name is not None:
        department.name = name
    if code is not None:
        department.code = code
    session.flush()
    return department
    
def delete_department_by_id(session: Session, department_id: int) -> bool:
    department = session.get(Department, department_id)
    if department is None:
        return False
    
    session.delete(department)
    session.flush()
    return True

def get_all_departments(session: Session) -> list[Department]:
    stmt = select(Department)
    result = session.execute(stmt).scalars().all()
    return result