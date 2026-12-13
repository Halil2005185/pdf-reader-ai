from pathlib import Path

import psycopg

from app.config.settings import DATABASE_URL

SCHEMA_FILE = Path(__file__).resolve().parent.parent / "sql" / "schema.sql"


def init_db():
    """Create tables/extensions if they don't exist yet."""
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute(SCHEMA_FILE.read_text(encoding="utf-8"))
