def calculate_completion(total_files, available_files):
    if total_files == 0:
        return 0

    percentage = (available_files / total_files) * 100

    return percentage
result = calculate_completion(10, 8)

print("Completion:", result, "%")
def count_file_status(files):
    available = 0
    missing = 0
    incorrect = 0

    for status in files:
        if status == "available":
            available += 1
        elif status == "missing":
            missing += 1
        elif status == "incorrect":
            incorrect += 1
        else:
            raise ValueError("Invalid file status: " + status)

    return available, missing, incorrect
files = ["available", "missing", "available"]

a, m, i = count_file_status(files)

print("Available:", a)
print("Missing:", m)
print("Incorrectly named:", i)
def generate_summary(files):
    available, missing, incorrect = count_file_status(files)

    total = len(files)

    percentage = calculate_completion(total, available)

    summary = {
        "total": total,
        "available": available,
        "missing": missing,
        "incorrect": incorrect,
        "completion": percentage
    }

    return summary
files = ["available", "missing", "wrong"]

try:
    summary = generate_summary(files)
    print(summary)

except ValueError as e:
    print("Error:", e)