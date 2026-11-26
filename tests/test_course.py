from course_manager import connect_db

def test_database_connection():
    db = connect_db()

    assert db.is_connected()

    db.close()