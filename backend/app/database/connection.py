import psycopg
from pgvector.psycopg import register_vector

from app.config.settings import DATABASE_URL


def connect():
    """Open a new connection with pgvector support (used by background tasks too)."""
    conn = psycopg.connect(DATABASE_URL)
    register_vector(conn)
    return conn


def get_db():
    with connect() as conn:
        yield conn
