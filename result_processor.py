
def calculate_completion(total_files, available_files):
    if total_files == 0:
        return 0

    return (available_files / total_files) * 100


def count_file_status(files):
    available = 0
    missing = 0
    incorrect = 0

    for file in files:
        status = file[1] if isinstance(file, tuple) else file

        if status == "available":
            available += 1
        elif status == "missing":
            missing += 1
        elif status == "incorrect":
            incorrect += 1
        else:
            raise ValueError("Invalid file status: " + status)

    return available, missing, incorrect


def generate_summary(files):
    available, missing, incorrect = count_file_status(files)

    # Incorrect files are reported separately.
    # Only available and missing documents count toward completion.
    total = available + missing

    percentage = calculate_completion(total, available)

    return {
        "total": total,
        "available": available,
        "missing": missing,
        "incorrect": incorrect,
        "completion": percentage
    }
