COLUMNS = "id, course_id, filename, status, error, pages_count, created_at"


def create_document(conn, course_id: int, filename: str, storage_path: str):
    return conn.execute(
        f"INSERT INTO documents (course_id, filename, storage_path) "
        f"VALUES (%s, %s, %s) RETURNING {COLUMNS}",
        (course_id, filename, storage_path),
    ).fetchone()


def get_documents_by_course(conn, course_id: int):
    return conn.execute(
        f"SELECT {COLUMNS} FROM documents WHERE course_id = %s ORDER BY created_at DESC",
        (course_id,),
    ).fetchall()


def get_document(conn, document_id: int):
    return conn.execute(
        f"SELECT {COLUMNS} FROM documents WHERE id = %s", (document_id,)
    ).fetchone()


def get_storage_path(conn, document_id: int):
    row = conn.execute(
        "SELECT storage_path FROM documents WHERE id = %s", (document_id,)
    ).fetchone()
    return row[0] if row else None


def set_status(conn, document_id: int, status: str, error: str | None = None, pages_count: int | None = None):
    conn.execute(
        "UPDATE documents SET status = %s, error = %s, "
        "pages_count = COALESCE(%s, pages_count) WHERE id = %s",
        (status, error, pages_count, document_id),
    )


def delete_document(conn, document_id: int):
    return conn.execute(
        "DELETE FROM documents WHERE id = %s RETURNING storage_path", (document_id,)
    ).fetchone()
