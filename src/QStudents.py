from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

# اتصال به دیتابیس
engine = create_engine('sqlite:///school.db')
Base = declarative_base()

# تعریف جدول Student
class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    score = Column(Float)

# ساخت جدول
Base.metadata.create_all(engine)

# ساخت Session
Session = sessionmaker(bind=engine)
session = Session()

# =========================
# CREATE
# =========================
def add_student(name, score):
    student = Student(name=name, score=score)
    session.add(student)
    session.commit()
    print("Student added successfully.")

# =========================
# READ
# =========================
def get_all_students():
    students = session.query(Student).all()

    if not students:
        print("No students found.")
        return

    for student in students:
        print(f"ID: {student.id}")
        print(f"Name: {student.name}")
        print(f"Score: {student.score}")
        print("-" * 30)

# =========================
# UPDATE
# =========================
def update_student(student_id, new_name=None, new_score=None):
    student = session.query(Student).filter_by(id=student_id).first()

    if not student:
        print("Student not found.")
        return

    if new_name is not None:
        student.name = new_name

    if new_score is not None:
        student.score = new_score

    session.commit()
    print("Student updated successfully.")

# =========================
# DELETE
# =========================
def delete_student(student_id):
    student = session.query(Student).filter_by(id=student_id).first()

    if not student:
        print("Student not found.")
        return

    session.delete(student)
    session.commit()
    print("Student deleted successfully.")

# =========================
# TEST
# =========================

# Create
add_student("Mahan", 19.5)
add_student("Sara", 18.25)

# Read
get_all_students()

# Update
update_student(1, new_name="Ali", new_score=20)

# Delete
delete_student(2)

# Read again
get_all_students()