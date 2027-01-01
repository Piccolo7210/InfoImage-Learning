from sqlalchemy import text
from app.database import SessionLocal
from sqlalchemy.exc import IntegrityError
from app.crud.department import create_department, get_department_by_id, update_department_by_id, delete_department_by_id, get_all_departments
from app.crud.student import create_student, get_student_by_id, update_student_by_id, delete_student_by_id, get_all_students
from app.crud.course import create_course, get_course_by_id, update_course_by_id, delete_course_by_id, get_all_courses
from app.crud.enrollment import create_enrollment, get_enrollment_by_student_id, get_enrollment_by_course_id, delete_enrollment_by_id, delete_enrollment_by_student_and_course, update_enrollment_info

"""
try:
    with SessionLocal.begin() as session:
        cse = create_department(session, name="Computer Science and Engineering", code="CSE")
        eee = create_department(session, name="Electrical and Electronics Engineering", code="EEE")
        print("Departments created successfully.")
except IntegrityError as e:
    print("Error creating departments:", e)

with SessionLocal() as session:
    departments = get_all_departments(session)
    print("All Departments:")
    for department in departments:
        print(department)
"""

try: 
    with SessionLocal.begin() as session:
        student1 = create_student(session, name= "Mustakim Bin Mohsin", email = "mustakim@gmail.com", department_id = 1)
        print("Student1 created successfully.")
except IntegrityError as e:
    print("Error creating student1:", e)

print("\n\n\n\n")
with SessionLocal() as session:
    students = get_all_students(session)
    # print("All Students:")
    # for student in students:
    #     print(student)
    #     print("\n\n\n")
    #     print(f"Department: {student.department.name}")

    