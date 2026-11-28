import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password=os.getenv("DB_PASSWORD"),
        database="course_file_system"
    )


def add_course(name, code, department):

    # Input validation
    if not name.strip():
        print("Course name cannot be empty!")
        return

    if not code.strip():
        print("Course code cannot be empty!")
        return

    if not department.strip():
        print("Department cannot be empty!")
        return

    db = None
    cursor = None

    try:
        db = connect_db()
        cursor = db.cursor()

        query = """
        INSERT INTO courses
        (course_name, course_code, department)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (name, code, department))
        db.commit()

        print("Course added successfully!")

    except mysql.connector.Error as error:
        print("Database error:", error)

    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()


def view_courses():
    db = None
    cursor = None

    try:
        db = connect_db()
        cursor = db.cursor()

        cursor.execute("SELECT * FROM courses")
        courses = cursor.fetchall()

        for course in courses:
            print(course)

    except mysql.connector.Error as error:
        print("Database error:", error)

    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()


if __name__ == "__main__":
    view_courses()