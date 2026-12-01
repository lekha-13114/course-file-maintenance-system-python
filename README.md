# Course File Maintenance System

## 1. Project Overview

The Course File Maintenance System is a Python-based application designed to manage and verify course documents.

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
- MySQL database integration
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
- python-dotenv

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
├── database_scanner.py
├── naming.py
├── result_processor.py
├── report_generator.py
├── course_file_system.sql
└── README.md
```

## 5. Installation

Install Python and the required libraries.

```bash
pip install flask pytest reportlab mysql-connector-python python-dotenv
```

MySQL Server and MySQL Workbench should also be installed.

6. Database Configuration

Start your MySQL Server.

Open MySQL Workbench.

Import course_file_system.sql to create the database, tables and sample records.

Create a .env file in the project root folder.

Add the following line to .env:

DB_PASSWORD=your_mysql_password

Replace your_mysql_password with your local MySQL password.

Important: Do not upload the .env file or database password to GitHub.

7. Running the Application

Run the following command from the project folder:

python app.py

Open the application in your browser:

http://127.0.0.1:5000/

Select the course, upload the course folder and click Scan Folder.

The application displays the scanning results and completion percentage.

8. Report Generation

The application supports:

CSV report download

PDF report download

Reports include the selected course name, file statuses and completion summary.

9. Running Tests

Run all local tests using:

python -m pytest -v

The project currently has 12 passing automated tests.

Database-related tests require a working MySQL connection.

10. GitHub Actions

GitHub Actions is used to automatically execute the independent Python tests when code is pushed to GitHub or a pull request is created.

This helps verify that the tested functionality continues to work after code changes.

11. Expected Output

The application classifies course documents into three categories:

Available: Correctly named documents with accepted file extensions.

Missing: Required documents that have not been uploaded.

Incorrect: Documents that do not satisfy the naming or file-type requirements.

The dashboard displays the document status and overall completion percentage.