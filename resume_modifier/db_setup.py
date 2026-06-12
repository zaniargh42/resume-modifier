import sqlite3
from config import DB_PATH

def setup_database():
    """Creates the applications table if it does not exist and handles schema migrations."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create table if it doesn't exist
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company_name TEXT NOT NULL,
            role_title TEXT,
            role_summary TEXT,
            company_goals TEXT,
            date TEXT NOT NULL,
            job_description TEXT NOT NULL,
            final_skills_section TEXT NOT NULL
        )
    """)

    # Migration: Check for missing columns and add them if necessary
    # This prevents "no column named role_summary" errors when updating the project
    cursor.execute("PRAGMA table_info(applications)")
    columns = [column[1] for column in cursor.fetchall()]

    missing_columns = []
    if "role_summary" not in columns:
        missing_columns.append("role_summary TEXT")
    if "company_goals" not in columns:
        missing_columns.append("company_goals TEXT")

    for col_def in missing_columns:
        column_name = col_def.split()[0]
        try:
            cursor.execute(f"ALTER TABLE applications ADD COLUMN {col_def}")
            print(f"Migrated database: Added column {column_name}")
        except sqlite3.OperationalError as e:
            print(f"Migration warning: {e}")

    conn.commit()
    conn.close()
    print("Database ready.")

if __name__ == "__main__":
    setup_database()
