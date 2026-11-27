import csv
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from result_processor import generate_summary
def generate_csv_report(files, filename="course_report.csv"):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Course File Maintenance Report"])
        writer.writerow(["Course Name", "Python Programming"])
        statuses = [status for file_name, status in files]
        summary = generate_summary(statuses)

        writer.writerow(["Completion", str(round(summary["completion"], 2)) + "%"])
        writer.writerow([])
        writer.writerow(["File Name", "Status"])

        for file_name, status in files:
            writer.writerow([file_name, status])
files = [
    ("Syllabus.pdf", "available"),
    ("Lesson_Plan.pdf", "missing"),
    ("Notes.pdf", "incorrect")
]

generate_csv_report(files)
def generate_pdf_report(files, filename="course_report.pdf"):
    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(
        "Course File Maintenance Report",
        styles["Title"]
    ))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph(
        "Course Name: Python Programming",
        styles["Normal"]
    ))

    statuses = [status for file_name, status in files]
    summary = generate_summary(statuses)

    elements.append(Paragraph(
    f"Completion: {round(summary['completion'], 2)}%",
    styles["Normal"]
   ))

    elements.append(Spacer(1, 20))

    data = [["File Name", "Status"]]

    for file_name, status in files:
        data.append([file_name, status])

    table = Table(data)
    table.setStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightblue),
        ("GRID", (0, 0), (-1, -1), 1, colors.black)
    ])

    elements.append(table)

    doc.build(elements)

print("CSV report generated successfully!")
generate_pdf_report(files)
print("PDF report generated successfully!")