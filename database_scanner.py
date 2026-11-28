import os
import re
DOCUMENT_MAPPING = {
    "Syllabus": "SYLLABUS",
    "Lesson_Plan": "COURSE_PLAN",
    "Lecture_Notes": "LECTURE_NOTES",
    "Attendance": "ATTENDANCE",
    "Assignment": "ASSIGNMENT",
    "Notes": "NOTES",
    "Question_Bank": "QUESTION_BANK"
}
def scan_folder_db(folder_path, course_code, required_files):

    results = []
    found_documents = set()

    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if not os.path.isfile(file_path):
            continue

        match = re.fullmatch(
            r"(\d{4}-\d{2})_([A-Z0-9]+)_([A-Z0-9_]+)\.(\w+)",
            filename
        )

        if not match:
            results.append((filename, "incorrect"))
            continue

        year, code, doc_code, ext = match.groups()

        if code != course_code:
            results.append((filename, "incorrect"))
            continue

        valid = False

        for required_name, file_type in required_files:

            document_name = os.path.splitext(required_name)[0]
            expected_code = DOCUMENT_MAPPING.get(document_name)

            if expected_code == doc_code:

                allowed_extension = {
                    "PDF": ["pdf"],
                    "Excel": ["xlsx", "xls"]
                }

                if ext.lower() in allowed_extension.get(file_type, []):
                    valid = True
                    found_documents.add(doc_code)

                break

        if valid:
            results.append((filename, "available"))
        else:
            results.append((filename, "incorrect"))

    for required_name, file_type in required_files:

        document_name = os.path.splitext(required_name)[0]
        expected_code = DOCUMENT_MAPPING.get(document_name)

        if expected_code and expected_code not in found_documents:
            results.append((required_name, "missing"))

    return results