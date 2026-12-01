import re
from difflib import get_close_matches

YEAR_PATTERN = r"\d{4}-\d{2}"
COURSE_PATTERN = r"\d{2}[A-Z]{2}\d{4}"   # e.g. 25IT1833


def generate_name(year, course_code, doc_code, ext):
    if not re.fullmatch(YEAR_PATTERN, year):
        raise ValueError("Academic year must look like 2026-27")
    if not re.fullmatch(COURSE_PATTERN, course_code):
        raise ValueError("Invalid course code")
    return f"{year}_{course_code}_{doc_code}.{ext.lower()}"


def validate_name(filename, course_code, checklist):
    """Return (is_valid, reason, suggestion)."""
    m = re.fullmatch(
        rf"({YEAR_PATTERN})_({re.escape(course_code)})_([A-Za-z0-9_]+)\.(\w+)",
        filename,
    )
    if not m:
        return False, "Does not match YEAR_COURSECODE_DOCCODE.ext", None
    year, _, doc, ext = m.groups()
    item = checklist.get(doc)
    if item is None:
        guess = get_close_matches(doc, checklist.keys(), n=1)
        return False, f"Unknown document code '{doc}'", guess[0] if guess else None
    if ext.lower() not in item["extensions"]:
        return False, f"Extension .{ext} not allowed", None
    return True, "OK", None