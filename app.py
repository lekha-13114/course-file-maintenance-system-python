from flask import Flask, render_template, send_file, request, redirect
from werkzeug.utils import secure_filename
from report_generator import generate_csv_report, generate_pdf_report
from result_processor import generate_summary
from file_scanner import scan_folder
import os
import tempfile
import shutil
app = Flask(__name__)
files = []
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
@app.route("/scan", methods=["POST"])
def scan():
    global files

    course_code = request.form.get("course_code")
    uploaded_files = request.files.getlist("files")

    if not course_code or not uploaded_files:
        return "Please select a folder and enter a course code."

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
    files = scan_folder(UPLOAD_FOLDER, course_code)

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
        total=total,
        available=available,
        missing=missing,
        incorrect=incorrect,
        completion=round(completion, 2)
    )

@app.route("/download/csv")
def download_csv():
    generate_csv_report(files)
    return send_file("course_report.csv", as_attachment=True)


@app.route("/download/pdf")
def download_pdf():
    generate_pdf_report(files)
    return send_file("course_report.pdf", as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)