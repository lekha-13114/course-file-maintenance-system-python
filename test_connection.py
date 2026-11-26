import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR PASSWORD",
    database="course_file_system"
)

if mydb.is_connected():
    print("MySQL connected successfully!")

mydb.close()