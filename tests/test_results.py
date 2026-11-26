from result_processor import (
    calculate_completion,
    count_file_status,
    generate_summary
)


def test_calculate_completion():
    assert calculate_completion(10, 8) == 80.0


def test_count_file_status():
    files = ["available", "missing", "incorrect"]

    assert count_file_status(files) == (1, 1, 1)


def test_generate_summary():
    files = ["available", "missing", "available"]

    summary = generate_summary(files)

    assert summary["total"] == 3
    assert summary["available"] == 2
    assert summary["missing"] == 1
    assert summary["completion"] == 66.66666666666666


def test_invalid_status():
    files = ["available", "wrong"]

    try:
        count_file_status(files)
    except ValueError:
        assert True
    else:
        assert False