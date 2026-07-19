from flask import Flask, render_template, request, redirect, url_for
from config import Config
from models import db, Department, Student, Profile, Course

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Create Database
with app.app_context():
    db.create_all()


# ---------------- Home ----------------
@app.route("/")
def index():

    total_students = Student.query.count()
    total_departments = Department.query.count()
    total_courses = Course.query.count()

    return render_template(
        "index.html",
        total_students=total_students,
        total_departments=total_departments,
        total_courses=total_courses
    )

# ---------------- Add Department ----------------

@app.route("/add_department", methods=["GET", "POST"])
def add_department():
    if request.method == "POST":
        name = request.form["name"]

        department = Department(name=name)

        db.session.add(department)
        db.session.commit()

        return redirect(url_for("departments"))

    return render_template("add_department.html")


# ---------------- Add Student ----------------

@app.route("/add_student", methods=["GET", "POST"])
def add_student():

    departments = Department.query.all()

    if request.method == "POST":

        student = Student(
            name=request.form["name"],
            email=request.form["email"],
            department_id=request.form["department"]
        )

        db.session.add(student)
        db.session.commit()

        return redirect(url_for("students"))

    return render_template(
        "add_student.html",
        departments=departments
    )


# ---------------- Add Profile ----------------

@app.route("/add_profile", methods=["GET", "POST"])
def add_profile():

    students = Student.query.all()

    if request.method == "POST":

        profile = Profile(
            phone=request.form["phone"],
            address=request.form["address"],
            student_id=request.form["student"]
        )

        db.session.add(profile)
        db.session.commit()

        return redirect(url_for("students"))

    return render_template(
        "add_profile.html",
        students=students
    )


# ---------------- Add Course ----------------

@app.route("/add_course", methods=["GET", "POST"])
def add_course():

    if request.method == "POST":

        course = Course(
            course_name=request.form["course_name"]
        )

        db.session.add(course)
        db.session.commit()

        return redirect(url_for("courses"))

    return render_template("add_course.html")


# ---------------- Enroll Student ----------------

@app.route("/enroll", methods=["GET", "POST"])
def enroll():

    students = Student.query.all()
    courses = Course.query.all()

    if request.method == "POST":

        student = Student.query.get(request.form["student"])
        course = Course.query.get(request.form["course"])

        student.courses.append(course)

        db.session.commit()

        return redirect(url_for("students"))

    return render_template(
        "enroll.html",
        students=students,
        courses=courses
    )


# ---------------- View Departments ----------------

@app.route("/departments")
def departments():

    departments = Department.query.all()

    return render_template(
        "departments.html",
        departments=departments
    )


# ---------------- View Students ----------------

@app.route("/students")
def students():

    students = Student.query.all()

    return render_template(
        "students.html",
        students=students
    )


# ---------------- View Courses ----------------

@app.route("/courses")
def courses():

    courses = Course.query.all()

    return render_template(
        "courses.html",
        courses=courses
    )


if __name__ == "__main__":
    app.run(debug=True)
    