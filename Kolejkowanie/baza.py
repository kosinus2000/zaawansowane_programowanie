import sqlite3
from pathlib import Path

# Baza zawsze obok tego pliku, niezależnie od folderu, z którego odpalasz skrypt.
DB_FILE = Path(__file__).parent / "queue.db"


def polacz() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row     
    return conn


def utworz_tabele() -> None:
    conn = polacz()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS queue (
            id INTEGER PRIMARY KEY,
            status VARCHAR(100) NOT NULL DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP 
        )
    """)
    conn.commit()
    conn.close()


if __name__ == "__main__":
    utworz_tabele()
