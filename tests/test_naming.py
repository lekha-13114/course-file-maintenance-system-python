import pytest
from naming import generate_name, validate_name

COURSE = "25IT1833"
CHECKLIST = {
    "CAT1_QP": {"name": "CAT-1 Question Paper", "required": True, "extensions": ["pdf", "docx"]},
    "SYLLABUS": {"name": "Syllabus", "required": True, "extensions": ["pdf"]},
}


# ---------- generate_name ----------
def test_generate_valid():
    assert generate_name("2026-27", COURSE, "CAT1_QP", "pdf") == "2026-27_25IT1833_CAT1_QP.pdf"


def test_generate_lowercases_extension():
    assert generate_name("2026-27", COURSE, "CAT1_QP", "PDF").endswith(".pdf")


@pytest.mark.parametrize("year", ["26-27", "2026-2027", "", "abcd-ef", "2026/27"])
def test_generate_bad_year(year):
    with pytest.raises(ValueError):
        generate_name(year, COURSE, "CAT1_QP", "pdf")


@pytest.mark.parametrize("code", ["25it1833", "2IT1833", "", "25IT183", "ABCDEFGH"])
def test_generate_bad_course(code):
    with pytest.raises(ValueError):
        generate_name("2026-27", code, "CAT1_QP", "pdf")


# ---------- validate_name ----------
def test_validate_valid():
    assert validate_name("2026-27_25IT1833_CAT1_QP.pdf", COURSE, CHECKLIST) == (True, "OK", None)


def test_validate_uppercase_extension_ok():
    valid, _, _ = validate_name("2026-27_25IT1833_CAT1_QP.PDF", COURSE, CHECKLIST)
    assert valid


@pytest.mark.parametrize("filename", [
    "2026-2027_25IT1833_CAT1_QP.pdf",   # wrong year format
    "26-27_25IT1833_CAT1_QP.pdf",       # short year
    "2026-27_24CS1111_CAT1_QP.pdf",     # wrong course code
    "2026-27_CAT1_QP.pdf",              # missing course code
    "2026-27-25IT1833-CAT1_QP.pdf",     # dashes instead of underscores
    "2026-27_25IT1833_CAT1_QP .pdf",    # extra space
    " 2026-27_25IT1833_CAT1_QP.pdf",    # leading space
    "2026-27_25IT1833_CAT1_QP",         # no extension
    "",                                 # empty string
])
def test_validate_bad_shape(filename):
    valid, reason, suggestion = validate_name(filename, COURSE, CHECKLIST)
    assert valid is False
    assert suggestion is None


def test_validate_unknown_code_with_suggestion():
    valid, reason, suggestion = validate_name("2026-27_25IT1833_CAT1_QB.pdf", COURSE, CHECKLIST)
    assert valid is False
    assert "Unknown document code" in reason
    assert suggestion == "CAT1_QP"


def test_validate_unknown_code_no_suggestion():
    valid, reason, suggestion = validate_name("2026-27_25IT1833_ZZZZZZ.pdf", COURSE, CHECKLIST)
    assert valid is False
    assert suggestion is None


def test_validate_disallowed_extension():
    valid, reason, _ = validate_name("2026-27_25IT1833_CAT1_QP.exe", COURSE, CHECKLIST)
    assert valid is False
    assert "not allowed" in reason


def test_validate_empty_checklist():
    valid, reason, suggestion = validate_name("2026-27_25IT1833_CAT1_QP.pdf", COURSE, {})
    assert valid is False
    assert suggestion is None