from flask import Flask, render_template, send_file, request, redirect
from werkzeug.utils import secure_filename
from report_generator import generate_csv_report, generate_pdf_report
from result_processor import generate_summary
from database_scanner import scan_folder_db
from course_manager import connect_db
import os
import shutil
app = Flask(__name__)
files = []
current_course_name = ""
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.route("/scan", methods=["POST"])
def scan():
    global files, current_course_name

    course_code = request.form.get("course_code")
    uploaded_files = request.files.getlist("files")

    if not course_code or not uploaded_files:
        return "Please select a folder and enter a course code."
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
        return "Course not found."

    course_id = course[0]
    current_course_name = course[1]

    cursor.execute(
    "SELECT file_name, file_type FROM required_files WHERE course_id = %s",
    (course_id,)
    )

    required_files = cursor.fetchall()

    cursor.close()
    db.close()

    # Clear files from the previous scan
    shutil.rmtree(UPLOAD_FOLDER, ignore_errors=True)
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    # Save the newly selected folder's files
    for file in uploaded_files:
        if file.filename:
            safe_name = secure_filename(os.path.basename(file.filename))

            if safe_name:
                file.save(os.path.join(UPLOAD_FOLDER, safe_name))

    # Scan the uploaded folder
    files = scan_folder_db(UPLOAD_FOLDER, course_code, required_files)
    return redirect("/")


@app.route("/")
def dashboard():

    summary = generate_summary(files)

    total = summary["total"]
    available = summary["available"]
    missing = summary["missing"]
    incorrect = summary["incorrect"]
    completion = summary["completion"]

    return render_template(
        "index.html",
        files=files,
        courses=courses,
        total=total,
        available=available,
        missing=missing,
        incorrect=incorrect,
        completion=round(completion, 2)
    )
db = connect_db()
cursor = db.cursor()

cursor.execute("SELECT * FROM courses")
courses = cursor.fetchall()

cursor.close()
db.close()
@app.route("/download/csv")
def download_csv():
    generate_csv_report(files, current_course_name)
    return send_file("course_report.csv", as_attachment=True)


@app.route("/download/pdf")
def download_pdf():
    generate_pdf_report(files, current_course_name)
    return send_file("course_report.pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)