import sqlite3
from contextlib import contextmanager
from pathlib import Path
DB_PATH = Path(__file__).resolve().parent /"customers.db"
@contextmanager
def get_db():
    conn=sqlite3.connect(DB_PATH)
    conn.row_factory=sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
def init_db():
    with get_db() as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT NOT NULL,amount REAL NOT NULL CHECK(amount>=0))")

