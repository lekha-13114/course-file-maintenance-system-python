from flask import Flask, render_template, send_file
from report_generator import generate_csv_report, generate_pdf_report
from result_processor import generate_summary
app = Flask(__name__)

files = [
    ("Syllabus.pdf", "available"),
    ("Lesson_Plan.pdf", "missing"),
    ("Notes.pdf", "incorrect")
]

@app.route("/")
def dashboard():

    statuses = [status for name, status in files]

    summary = generate_summary(statuses)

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