def create_course(conn , name : str):
    return conn.execute(
        "INSERT INTO  courses (name) VALUES (%s) RETURNING id, name, created_at",
        (name,),
    ).fetchone()

def get_all_courses(conn):
    return conn.execute(
        "SELECT id, name, created_at FROM courses ORDER BY created_at DESC"
    ).fetchall()

def get_course(conn, course_id: int):
    return conn.execute(
        "SELECT id, name, created_at FROM courses WHERE id = %s", (course_id,)
    ).fetchone()


def delete_course(conn, course_id: int):
    return conn.execute(
        "DELETE FROM courses WHERE id = %s RETURNING id", (course_id,)
    ).fetchone()
