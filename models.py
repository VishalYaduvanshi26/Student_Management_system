from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# ---------------- Many-to-Many ----------------

student_course = db.Table(
    "student_course",

    db.Column("student_id", db.Integer,
              db.ForeignKey("student.id")),

    db.Column("course_id", db.Integer,
              db.ForeignKey("course.id"))
)

# ---------------- One-to-Many ----------------

class Department(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    students = db.relationship("Student", backref="department")


# ---------------- One-to-One ----------------

class Student(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    email = db.Column(db.String(100), unique=True)

    department_id = db.Column(
        db.Integer,
        db.ForeignKey("department.id")
    )

    profile = db.relationship(
        "Profile",
        backref="student",
        uselist=False
    )

    courses = db.relationship(
        "Course",
        secondary=student_course,
        backref="students"
    )


class Profile(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    phone = db.Column(db.String(20))

    address = db.Column(db.String(200))

    student_id = db.Column(
        db.Integer,
        db.ForeignKey("student.id")
    )


class Course(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    course_name = db.Column(db.String(100))