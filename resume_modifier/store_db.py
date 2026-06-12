import sqlite3
import datetime
from config import DB_PATH

def store_application(company_name, role_title, role_summary, company_goals, jd_text, final_skills_section):
    """Stores the application record in the SQLite database."""
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        date_str = datetime.datetime.now().strftime("%Y-%m-%d")

        cursor.execute("""
            INSERT INTO applications (company_name, role_title, role_summary, company_goals, date, job_description, final_skills_section)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            company_name,
            role_title,
            role_summary,
            company_goals,
            date_str,
            jd_text,
            final_skills_section
        ))

        conn.commit()
        row_id = cursor.lastrowid
        conn.close()

        print(f"Record stored in database with ID: {row_id}")
        print(f"Company: {company_name}")
        print(f"Role: {role_title}")
        print(f"Date: {date_str}")
        return row_id
    except Exception as e:
        print(f"Error storing record in database: {e}")
        raise

if __name__ == "__main__":
    # Example usage:
    # store_application("Test Co", "Dev", "JD text", "Skills text")
    pass
