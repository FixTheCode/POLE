import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SQL_FILE = ROOT / "schema" / "seed_pole_sqlite.sql"
DB_FILE = ROOT / "schema" / "pole.sqlite"


def main() -> None:
    if not SQL_FILE.exists():
        raise FileNotFoundError(f"Seed SQL file not found: {SQL_FILE}")

    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    try:
        sql = SQL_FILE.read_text(encoding="utf-8")
        conn.executescript(sql)
        conn.commit()
        print(f"Created SQLite database at {DB_FILE}")
    finally:
        conn.close()


if __name__ == "__main__":
    main()
