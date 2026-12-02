import pytest

from checklist import validate_checklist, validate_required_documents
from file_scanner import scan_files


CHECKLIST = {
    "CAT1_QP": {
        "name": "CAT-1 Question Paper",
        "required": True,
        "extensions": ["pdf", "docx"]
    },
    "SYLLABUS": {
        "name": "Syllabus",
        "required": True,
        "extensions": ["pdf"]
    },
    "NOTES": {
        "name": "Lecture Notes",
        "required": False,
        "extensions": ["pdf"]
    }
}


# ---------- Checklist validation ----------

def test_validate_empty_checklist_structure():
    assert validate_checklist({}) is True


@pytest.mark.parametrize("invalid_checklist", [
    [],
    "invalid",
    None,
    123,
    {"BAD-CODE": {"name": "Test", "required": True, "extensions": ["pdf"]}},
    {"DOC": "not a dictionary"},
    {"DOC": {"name": "", "required": True, "extensions": ["pdf"]}},
    {"DOC": {"name": "Test", "required": "yes", "extensions": ["pdf"]}},
    {"DOC": {"name": "Test", "required": True, "extensions": []}},
    {"DOC": {"name": "Test", "required": True, "extensions": "pdf"}},
    {"DOC": {"name": "Test", "required": True, "extensions": [""]}},
    {"DOC": {"name": "Test", "required": True, "extensions": ["pdf!"]}},
])
def test_validate_checklist_rejects_invalid_data(invalid_checklist):
    with pytest.raises(ValueError):
        validate_checklist(invalid_checklist)


def test_validate_checklist_accepts_valid_data():
    assert validate_checklist(CHECKLIST) is True


# ---------- Required document validation ----------

def test_required_documents_returns_missing_documents():
    missing = validate_required_documents(
        CHECKLIST, ["CAT1_QP"]
    )
    assert missing == ["SYLLABUS"]


def test_required_documents_returns_empty_when_all_submitted():
    missing = validate_required_documents(
        CHECKLIST, ["CAT1_QP", "SYLLABUS", "NOTES"]
    )
    assert missing == []


def test_required_documents_ignores_optional_documents():
    missing = validate_required_documents(
        CHECKLIST, ["CAT1_QP", "SYLLABUS"]
    )
    assert missing == []


def test_required_documents_accepts_set():
    missing = validate_required_documents(
        CHECKLIST, {"CAT1_QP", "SYLLABUS"}
    )
    assert missing == []


@pytest.mark.parametrize("submitted", ["CAT1_QP", None, 123])
def test_required_documents_rejects_invalid_submitted_codes(submitted):
    with pytest.raises(ValueError):
        validate_required_documents(CHECKLIST, submitted)


# ---------- File scanner ----------

def test_scan_files_valid_and_invalid_names(tmp_path):
    (tmp_path / "2026-27_25IT1833_CAT1_QP.pdf").write_text("sample")
    (tmp_path / "wrongname.pdf").write_text("sample")

    results = scan_files(tmp_path, "25IT1833", CHECKLIST)

    assert len(results) == 2
    assert results[0]["valid"] is True
    assert results[1]["valid"] is False


def test_scan_files_detects_unsupported_extension(tmp_path):
    (tmp_path / "2026-27_25IT1833_CAT1_QP.exe").write_text("sample")

    results = scan_files(tmp_path, "25IT1833", CHECKLIST)

    assert len(results) == 1
    assert results[0]["valid"] is False
    assert "not allowed" in results[0]["reason"]


def test_scan_files_ignores_subfolders(tmp_path):
    (tmp_path / "2026-27_25IT1833_CAT1_QP.pdf").write_text("sample")
    (tmp_path / "subfolder").mkdir()

    results = scan_files(tmp_path, "25IT1833", CHECKLIST)

    assert len(results) == 1
    assert results[0]["valid"] is True


def test_scan_files_rejects_missing_folder(tmp_path):
    missing_folder = tmp_path / "missing"

    with pytest.raises(ValueError, match="Folder does not exist"):
        scan_files(missing_folder, "25IT1833", CHECKLIST)


def test_scan_files_rejects_file_instead_of_folder(tmp_path):
    file_path = tmp_path / "sample.txt"
    file_path.write_text("sample")

    with pytest.raises(ValueError, match="not a folder"):
        scan_files(file_path, "25IT1833", CHECKLIST)


def test_scan_empty_folder_returns_empty_list(tmp_path):
    assert scan_files(tmp_path, "25IT1833", CHECKLIST) == []
