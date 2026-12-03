
from flask import Flask, render_template, send_file, request, redirect, session
from werkzeug.utils import secure_filename
from functools import wraps
from report_generator import generate_csv_report, generate_pdf_report
from result_processor import generate_summary
from database_scanner import scan_folder_db
from course_manager import connect_db
import os
import shutil

app = Flask(__name__)

app.secret_key = os.getenv("FLASK_SECRET_KEY", "demo-secret-change-this")

USERNAME = os.getenv("APP_USERNAME", "admin")
PASSWORD = os.getenv("APP_PASSWORD", "admin123")

files = []
current_course_name = ""
current_course_code = ""

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def login_required(route):
    @wraps(route)
    def wrapper(*args, **kwargs):
        if "username" not in session:
            return redirect("/login")
        return route(*args, **kwargs)
    return wrapper


def get_required_files(course_code):
    db = connect_db()
    cursor = db.cursor()

    cursor.execute(
        "SELECT course_id, course_name FROM courses WHERE course_code = %s",
        (course_code,)
    )

    course = cursor.fetchone()

    if course is None:
        cursor.close()
        db.close()
        return None, None, None

    course_id = course[0]
    course_name = course[1]

    cursor.execute(
        "SELECT file_name, file_type FROM required_files WHERE course_id = %s",
        (course_id,)
    )

    required_files = cursor.fetchall()

    cursor.close()
    db.close()

    return course_name, required_files, course_id


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == USERNAME and password == PASSWORD:
            session["username"] = username
            return redirect("/")

        return render_template(
            "login.html",
            error="Invalid username or password."
        )

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


@app.route("/scan", methods=["POST"])
@login_required
def scan():
    global files, current_course_name, current_course_code

    course_code = request.form.get("course_code")
    uploaded_files = request.files.getlist("files")

    if not course_code or not uploaded_files:
        return "Please select a course and folder."

    course_name, required_files, course_id = get_required_files(course_code)

    if course_id is None:
        return "Course not found."

    current_course_code = course_code
    current_course_name = course_name

    shutil.rmtree(UPLOAD_FOLDER, ignore_errors=True)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    for file in uploaded_files:
        if file.filename:
            safe_name = secure_filename(os.path.basename(file.filename))

            if safe_name:
                file.save(os.path.join(UPLOAD_FOLDER, safe_name))

    files = scan_folder_db(
        UPLOAD_FOLDER,
        course_code,
        required_files
    )

    return redirect("/")


@app.route("/upload-additional", methods=["POST"])
@login_required
def upload_additional():
    global files

    uploaded_file = request.files.get("additional_file")

    if not current_course_code:
        return "Please scan a course first."

    if not uploaded_file or not uploaded_file.filename:
        return "Please select a file to upload."

    safe_name = secure_filename(os.path.basename(uploaded_file.filename))

    if not safe_name:
        return "Invalid filename."

    uploaded_file.save(os.path.join(UPLOAD_FOLDER, safe_name))

    course_name, required_files, course_id = get_required_files(
        current_course_code
    )

    if course_id is None:
        return "Course not found."

    files = scan_folder_db(
        UPLOAD_FOLDER,
        current_course_code,
        required_files
    )

    return redirect("/")


@app.route("/")
def home():
    if "username" not in session:
        return redirect("/login")
    return redirect("/dashboard")


@app.route("/dashboard")
@login_required
def dashboard():
    summary = generate_summary(files)

    return render_template(
        "index.html",
        files=files,
        courses=courses,
        current_course_name=current_course_name,
        total=summary["total"],
        available=summary["available"],
        missing=summary["missing"],
        incorrect=summary["incorrect"],
        completion=round(summary["completion"], 2)
    )


db = connect_db()
cursor = db.cursor()
cursor.execute("SELECT * FROM courses")
courses = cursor.fetchall()
cursor.close()
db.close()


@app.route("/download/csv")
@login_required
def download_csv():
    generate_csv_report(files, current_course_name)
    return send_file("course_report.csv", as_attachment=True)


@app.route("/download/pdf")
@login_required
def download_pdf():
    generate_pdf_report(files, current_course_name)
    return send_file("course_report.pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
