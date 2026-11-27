from naming import generate_name, validate_name
import pytest

checklist = {
    "SYLLABUS": {
        "name": "Syllabus",
        "required": True,
        "extensions": ["pdf"]
    }
}


def test_generate_name():
    name = generate_name("2026-27", "25IT1833", "SYLLABUS", "PDF")
    assert name == "2026-27_25IT1833_SYLLABUS.pdf"


def test_invalid_year():
    with pytest.raises(ValueError):
        generate_name("2026", "25IT1833", "SYLLABUS", "pdf")


def test_invalid_course_code():
    with pytest.raises(ValueError):
        generate_name("2026-27", "INVALID", "SYLLABUS", "pdf")


def test_valid_filename():
    result = validate_name(
        "2026-27_25IT1833_SYLLABUS.pdf",
        "25IT1833",
        checklist
    )
    assert result[0] is True


def test_invalid_extension():
    result = validate_name(
        "2026-27_25IT1833_SYLLABUS.docx",
        "25IT1833",
        checklist
    )
    assert result[0] is False