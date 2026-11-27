# Course File Maintenance System

## 1. Project Overview

The Course File Maintenance System is a Python-based application designed to help manage and verify course documents.

It checks whether required course documents are available, identifies missing or incorrectly named files, calculates completion percentage and generates reports.

## 2. Features

- Course document checklist management
- File naming validation
- Course folder upload through a web interface
- Automatic file scanning
- Detection of available, missing and incorrect files
- Course completion percentage calculation
- Flask-based dashboard
- CSV and PDF report generation
- Automated testing using pytest and GitHub Actions

## 3. Technologies Used

- Python
- MySQL
- Flask
- HTML and CSS
- Pytest
- Git and GitHub
- GitHub Actions
- ReportLab

## 4. Project Structure

```text
Course-File-Maintenance/
│
├── .github/
│   └── workflows/
│       └── python-tests.yml
│
├── tests/
│   ├── test_results.py
│   ├── test_naming.py
│   ├── test_checklist.py
│   └── test_course.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── app.py
├── course_manager.py
├── checklist_manager.py
├── checklist.py
├── checklist.json
├── file_scanner.py
├── naming.py
├── result_processor.py
├── report_generator.py
└── README.md
```

## 5. Installation

Install Python and the required libraries.

```bash
pip install flask pytest reportlab mysql-connector-python
```

MySQL Server must also be installed and configured for database-related features.

Configure the database connection using your local MySQL credentials. Do not upload passwords to GitHub.

## 6. Running the Application

Run the following command:

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000/
```

Enter the course code, select the course folder and click Scan Folder.

## 7. Running Tests

Run the independent Python tests:

```bash
python -m pytest tests/test_results.py tests/test_naming.py -v
```

Database-related tests require a working MySQL connection.

GitHub Actions automatically runs the independent tests when code is pushed or a