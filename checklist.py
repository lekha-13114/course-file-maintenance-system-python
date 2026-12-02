
import json
import os
import re

CHECKLIST_FILE = os.path.join(os.path.dirname(__file__), "checklist.json")
CODE_PATTERN = r"[A-Za-z0-9_]+"


def load_checklist(path=CHECKLIST_FILE):
    """Read the checklist file and return it as a dictionary."""
    with open(path, encoding="utf-8") as f:
        checklist = json.load(f)

    validate_checklist(checklist)
    return checklist


def save_checklist(checklist, path=CHECKLIST_FILE):
    """Validate and save the checklist dictionary."""
    validate_checklist(checklist)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(checklist, f, indent=2)


def _clean_extensions(extensions):
    """Clean and validate file extensions."""
    if not isinstance(extensions, (list, tuple)):
        raise ValueError("Extensions must be a list or tuple")

    if not all(isinstance(e, str) for e in extensions):
        raise ValueError("Extensions must contain only strings")

    cleaned = [
        e.strip().lower().lstrip(".")
        for e in extensions
        if e.strip()
    ]

    if not cleaned:
        raise ValueError("At least one file extension is required")

    if not all(re.fullmatch(r"[a-z0-9]+", e) for e in cleaned):
        raise ValueError("Invalid file extension")

    return cleaned


def validate_checklist(checklist):
    """Validate the structure and contents of a checklist."""

    if not isinstance(checklist, dict):
        raise ValueError("Checklist must be a dictionary")

    for code, item in checklist.items():

        if not isinstance(code, str) or not re.fullmatch(CODE_PATTERN, code):
            raise ValueError(f"Invalid document code: {code}")

        if not isinstance(item, dict):
            raise ValueError(f"Invalid entry for {code}")

        if not isinstance(item.get("name"), str) or not item["name"].strip():
            raise ValueError(f"Invalid name for {code}")

        if not isinstance(item.get("required"), bool):
            raise ValueError(f"Invalid required value for {code}")

        if not isinstance(item.get("extensions"), list) or not item["extensions"]:
            raise ValueError(f"Invalid extensions for {code}")

        if not all(
            isinstance(ext, str)
            and ext.strip()
            and re.fullmatch(r"[a-zA-Z0-9]+", ext.strip().lstrip("."))
            for ext in item["extensions"]
        ):
            raise ValueError(f"Invalid extension for {code}")

    return True


def validate_required_documents(checklist, submitted_codes):
    """Return required document codes that have not been submitted."""

    validate_checklist(checklist)

    if not isinstance(submitted_codes, (list, set, tuple)):
        raise ValueError("Submitted codes must be a list, set or tuple")

    missing = []

    for code, item in checklist.items():
        if item["required"] and code not in submitted_codes:
            missing.append(code)

    return missing


def add_item(checklist, code, name, required, extensions):
    """Add a new document type. Raises ValueError for bad or duplicate input."""

    if not isinstance(checklist, dict):
        raise ValueError("Checklist must be a dictionary")

    if not isinstance(code, str) or not re.fullmatch(CODE_PATTERN, code):
        raise ValueError("Code may only contain letters, digits and underscores")

    if code in checklist:
        raise ValueError(f"Code '{code}' already exists")

    if not isinstance(name, str) or not name.strip():
        raise ValueError("Name cannot be empty")

    if not isinstance(required, bool):
        raise ValueError("Required must be True or False")

    checklist[code] = {
        "name": name.strip(),
        "required": required,
        "extensions": _clean_extensions(extensions),
    }

    return checklist


def edit_item(checklist, code, name=None, required=None, extensions=None):
    """Change any of name / required / extensions for an existing code."""

    if code not in checklist:
        raise ValueError(f"Code '{code}' does not exist")

    if name is not None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name cannot be empty")
        checklist[code]["name"] = name.strip()

    if required is not None:
        if not isinstance(required, bool):
            raise ValueError("Required must be True or False")
        checklist[code]["required"] = required

    if extensions is not None:
        checklist[code]["extensions"] = _clean_extensions(extensions)

    return checklist


def delete_item(checklist, code):
    """Remove a document type. Raises ValueError if it does not exist."""

    if code not in checklist:
        raise ValueError(f"Code '{code}' does not exist")

    del checklist[code]
    return checklist
