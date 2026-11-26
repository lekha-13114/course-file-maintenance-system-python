from checklist_manager import get_required_files

def test_get_required_files():
    files = get_required_files(1)

    assert isinstance(files, list)
    assert "Syllabus.pdf" in files
    assert "Lesson_Plan.pdf" in files


def test_invalid_course_id():
    files = get_required_files(-1)

    assert files == []