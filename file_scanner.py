import os
from checklist import load_checklist
from naming import validate_name
def scan_folder(folder_path, course_code):

    checklist = load_checklist()

    results = []
    found_documents = set()
    for filename in os.listdir(folder_path):

        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path):

            is_valid, reason, suggestion = validate_name(
                filename, course_code, checklist
            )
            if is_valid:
                results.append((filename, "available"))
                doc_code = filename.split("_", 2)[2].rsplit(".", 1)[0]
                found_documents.add(doc_code)

            else:
                results.append((filename, "incorrect"))
    for doc_code, item in checklist.items():

        if item["required"] and doc_code not in found_documents:

            results.append((item["name"], "missing"))

    return results