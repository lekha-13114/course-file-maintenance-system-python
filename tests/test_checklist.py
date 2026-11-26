import pytest
from checklist import (load_checklist, save_checklist,
                       add_item, edit_item, delete_item)


def sample():
    return {"SYLLABUS": {"name": "Syllabus", "required": True, "extensions": ["pdf"]}}


def test_add_item():
    cl = add_item(sample(), "CAT1_QP", "CAT-1 Question Paper", True, ["pdf", "docx"])
    assert cl["CAT1_QP"]["name"] == "CAT-1 Question Paper"
    assert cl["CAT1_QP"]["extensions"] == ["pdf", "docx"]


def test_add_cleans_extensions():
    cl = add_item(sample(), "NOTES", "Notes", False, [".PDF", " Docx "])
    assert cl["NOTES"]["extensions"] == ["pdf", "docx"]


def test_add_to_empty_checklist():
    cl = add_item({}, "SYLLABUS", "Syllabus", True, ["pdf"])
    assert "SYLLABUS" in cl


def test_add_duplicate_raises():
    with pytest.raises(ValueError):
        add_item(sample(), "SYLLABUS", "Another", True, ["pdf"])


@pytest.mark.parametrize("code", ["", "BAD CODE", "bad-code", "code!"])
def test_add_invalid_code_raises(code):
    with pytest.raises(ValueError):
        add_item(sample(), code, "Name", True, ["pdf"])


def test_add_no_extensions_raises():
    with pytest.raises(ValueError):
        add_item(sample(), "NEW", "New", True, [])


def test_add_blank_name_raises():
    with pytest.raises(ValueError):
        add_item(sample(), "NEW", "   ", True, ["pdf"])


def test_edit_item():
    cl = edit_item(sample(), "SYLLABUS", name="Course Syllabus", required=False, extensions=["docx"])
    assert cl["SYLLABUS"] == {"name": "Course Syllabus", "required": False, "extensions": ["docx"]}


def test_edit_only_one_field_keeps_others():
    cl = edit_item(sample(), "SYLLABUS", required=False)
    assert cl["SYLLABUS"]["name"] == "Syllabus"
    assert cl["SYLLABUS"]["required"] is False


def test_edit_missing_raises():
    with pytest.raises(ValueError):
        edit_item(sample(), "NOPE", name="x")


def test_delete_item():
    cl = delete_item(sample(), "SYLLABUS")
    assert cl == {}


def test_delete_missing_raises():
    with pytest.raises(ValueError):
        delete_item(sample(), "NOPE")


def test_save_and_load_roundtrip(tmp_path):
    path = tmp_path / "test_checklist.json"
    original = sample()
    save_checklist(original, path)
    assert load_checklist(path) == original


def test_default_checklist_loads():
    cl = load_checklist()
    assert "CAT1_QP" in cl
    assert all({"name", "required", "extensions"} <= set(v) for v in cl.values())