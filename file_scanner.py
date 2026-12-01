
import os
from naming import validate_name


def scan_files(folder_path, course_code, checklist):
    """
    Scan a folder and validate every file's name.

    Returns a list of dictionaries containing each filename,
    its validation status, reason and possible suggestion.
    """

    if not os.path.exists(folder_path):
        raise ValueError("Folder does not exist")

    if not os.path.isdir(folder_path):
        raise ValueError("Provided path is not a folder")

    results = []

    for filename in sorted(os.listdir(folder_path)):
        file_path = os.path.join(folder_path, filename)

        # Ignore subfolders
        if not os.path.isfile(file_path):
            continue

        is_valid, reason, suggestion = validate_name(
            filename, course_code, checklist
        )

        results.append({
            "filename": filename,
            "valid": is_valid,
            "reason": reason,
            "suggestion": suggestion
        })

    return results
