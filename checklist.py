import json
import os
import re

CHECKLIST_FILE = os.path.join(os.path.dirname(__file__), "checklist.json")
CODE_PATTERN = r"[A-Za-z0-9_]+"   # same characters validate_name allows


def load_checklist(path=CHECKLIST_FILE):
    """Read the checklist file and return it as a dictionary."""
    with open(path) as f:
        return json.load(f)


def save_checklist(checklist, path=CHECKLIST_FILE):
    """Write the checklist dictionary back to the file."""
    with open(path, "w") as f:
        json.dump(checklist, f, indent=2)


def _clean_extensions(extensions):
    cleaned = [e.strip().lower().lstrip(".") for e in extensions if e.strip()]
    if not cleaned:
        raise ValueError("At least one file extension is required")
    return cleaned


def add_item(checklist, code, name, required, extensions):
    """Add a new document type. Raises ValueError for bad or duplicate input."""
    if not re.fullmatch(CODE_PATTERN, code or ""):
        raise ValueError("Code may only contain letters, digits and underscores")
    if code in checklist:
        raise ValueError(f"Code '{code}' already exists")
    if not name or not name.strip():
        raise ValueError("Name cannot be empty")
    checklist[code] = {
        "name": name.strip(),
        "required": bool(required),
        "extensions": _clean_extensions(extensions),
    }
    return checklist


def edit_item(checklist, code, name=None, required=None, extensions=None):
    """Change any of name / required / extensions for an existing code."""
    if code not in checklist:
        raise ValueError(f"Code '{code}' does not exist")
    if name is not None:
        if not name.strip():
            raise ValueError("Name cannot be empty")
        checklist[code]["name"] = name.strip()
    if required is not None:
        checklist[code]["required"] = bool(required)
    if extensions is not None:
        checklist[code]["extensions"] = _clean_extensions(extensions)
    return checklist


def delete_item(checklist, code):
    """Remove a document type. Raises ValueError if it does not exist."""
    if code not in checklist:
        raise ValueError(f"Code '{code}' does not exist")
    del checklist[code]
    return checklist