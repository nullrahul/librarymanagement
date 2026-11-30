"""
One-time database setup script for Library Management System.
Creates the database, tables, and loads sample data from library_management.sql.
"""

import os
from database import connect_database, DATABASE_NAME

SQL_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library_management.sql")
CHECK_TABLE = "books"


def setup_database():
    con = connect_database(use_db=False)
    if not con:
        raise SystemExit(1)

    cursor = con.cursor()
    try:
        cursor.execute(f"SHOW DATABASES LIKE '{DATABASE_NAME}'")
        if cursor.fetchone():
            cursor.execute(f"USE {DATABASE_NAME}")
            cursor.execute(f"SHOW TABLES LIKE '{CHECK_TABLE}'")
            if cursor.fetchone():
                cursor.execute(f"SELECT COUNT(*) FROM {CHECK_TABLE}")
                if cursor.fetchone()[0] > 0:
                    print(f"Database '{DATABASE_NAME}' is already initialized and ready.")
                    return

        print(f"Setting up '{DATABASE_NAME}' from {os.path.basename(SQL_FILE)}...")
        with open(SQL_FILE, "r", encoding="utf-8") as f:
            sql_script = f.read()

        for statement in sql_script.split(";"):
            lines = [line for line in statement.strip().splitlines() if not line.strip().startswith("--")]
            cleaned = "\n".join(lines).strip()
            if not cleaned:
                continue
            cursor.execute(cleaned)
            if cursor.with_rows:
                cursor.fetchall()

        con.commit()
        print(f"Database '{DATABASE_NAME}' created and sample data loaded successfully!")
    except Exception as err:
        con.rollback()
        print("Setup failed:", err)
        raise SystemExit(1)
    finally:
        cursor.close()
        con.close()


if __name__ == "__main__":
    setup_database()
