
import re
from difflib import get_close_matches

YEAR_PATTERN = r"\d{4}-\d{2}"
COURSE_PATTERN = r"\d{2}[A-Z]{2}\d{4}"


def generate_name(year, course_code, doc_code, ext):
    if not isinstance(year, str) or not re.fullmatch(YEAR_PATTERN, year):
        raise ValueError("Academic year must look like 2026-27")

    if not isinstance(course_code, str) or not re.fullmatch(COURSE_PATTERN, course_code):
        raise ValueError("Invalid course code")

    if not isinstance(doc_code, str) or not re.fullmatch(r"[A-Za-z0-9_]+", doc_code):
        raise ValueError("Invalid document code")

    if not isinstance(ext, str) or not re.fullmatch(r"[A-Za-z0-9]+", ext.strip().lstrip(".")):
        raise ValueError("Invalid file extension")

    return f"{year}_{course_code}_{doc_code}.{ext.strip().lstrip('.').lower()}"


def validate_name(filename, course_code, checklist):
    """Return (is_valid, reason, suggestion)."""

    if not isinstance(filename, str) or not filename.strip():
        return False, "Filename cannot be empty", None

    if not isinstance(course_code, str) or not re.fullmatch(COURSE_PATTERN, course_code):
        return False, "Invalid course code", None

    match = re.fullmatch(
        rf"({YEAR_PATTERN})_({re.escape(course_code)})_([A-Za-z0-9_]+)\.([A-Za-z0-9]+)",
        filename,
    )

    if not match:
        return False, "Does not match YEAR_COURSECODE_DOCCODE.ext", None

    year, _, doc, ext = match.groups()

    item = checklist.get(doc)

    if item is None:
        guess = get_close_matches(doc, checklist.keys(), n=1)
        suggestion = guess[0] if guess else None
        return False, f"Unknown document code '{doc}'", suggestion

    allowed_extensions = [
        extension.strip().lower().lstrip(".")
        for extension in item["extensions"]
    ]

    if ext.lower() not in allowed_extensions:
         return False, f"Extension .{ext} not allowed", None

    return True, "OK", None
