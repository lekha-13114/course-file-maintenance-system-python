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


def add_required_file(course_id, file_name, file_type):

    if not isinstance(course_id, int) or course_id <= 0:
        print("Invalid course ID!")
        return

    if not file_name.strip():
        print("File name cannot be empty!")
        return

    if not file_type.strip():
        print("File type cannot be empty!")
        return

    db = None
    cursor = None

    try:
        db = connect_db()
        cursor = db.cursor()

        query = """
        INSERT INTO required_files
        (course_id, file_name, file_type)
        VALUES (%s, %s, %s)
        """

        cursor.execute(query, (course_id, file_name, file_type))
        db.commit()

        print("Required file added successfully!")

    except mysql.connector.IntegrityError:
        print("This file already exists for this course, or the course ID does not exist!")

    except mysql.connector.Error as error:
        print("Database error:", error)

    finally:
        if cursor:
            cursor.close()
        if db and db.is_connected():
            db.close()
def get_required_files(course_id):
    db = connect_db()
    cursor = db.cursor()

    query = """
    SELECT file_name
    FROM required_files
    WHERE course_id = %s
    """

    cursor.execute(query, (course_id,))
    files = cursor.fetchall()

    cursor.close()
    db.close()

    return [file[0] for file in files]

if __name__ == "__main__":
    add_required_file(1, "Syllabus.pdf", "PDF")