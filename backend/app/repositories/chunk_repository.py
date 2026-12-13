def insert_chunks(conn, document_id: int, chunks: list[dict], embeddings: list):
    with conn.cursor() as cur:
        cur.executemany(
            "INSERT INTO chunks (document_id, page_number, chunk_index, content, embedding) "
            "VALUES (%s, %s, %s, %s, %s)",
            [
                (document_id, c["page_number"], c["chunk_index"], c["content"], emb)
                for c, emb in zip(chunks, embeddings)
            ],
        )


def search(conn, course_id: int, query_embedding, top_k: int, document_ids: list[int] | None = None):
    """Closest chunks to the question, only inside this course's ready documents."""
    sql = (
        "SELECT c.document_id, d.filename, c.page_number, c.content, "
        "       1 - (c.embedding <=> %s) AS score "
        "FROM chunks c JOIN documents d ON d.id = c.document_id "
        "WHERE d.course_id = %s AND d.status = 'ready' "
    )
    params: list = [query_embedding, course_id]
    if document_ids:
        sql += "AND d.id = ANY(%s) "
        params.append(document_ids)
    sql += "ORDER BY c.embedding <=> %s LIMIT %s"
    params += [query_embedding, top_k]
    return conn.execute(sql, params).fetchall()


def get_document_text(conn, document_id: int, limit_chars: int = 60000):
    rows = conn.execute(
        "SELECT page_number, content FROM chunks WHERE document_id = %s ORDER BY chunk_index",
        (document_id,),
    ).fetchall()
    parts, total = [], 0
    for page, content in rows:
        piece = f"[page {page}]\n{content}"
        if total + len(piece) > limit_chars:
            break
        parts.append(piece)
        total += len(piece)
    return "\n\n".join(parts)
