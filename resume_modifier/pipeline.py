import sys
from db_setup import setup_database
from read_jd import read_job_description
from extract_jd_data import extract_jd_data
from augment_skills import get_original_skills, augment_skills
from write_resume import update_resume
from store_db import store_application

def run_pipeline():
    """Executes the fully automated resume modification pipeline."""
    try:
        print("--- Starting Automated Resume Modifier Pipeline ---\n")

        # 0. Setup Database
        setup_database()

        # 1. Read Job Description
        jd_text = read_job_description()

        # 2. Extract JD Data (Summary and Hard Skills)
        print("\nStep 2: Extracting summary and skills from JD...")
        jd_data = extract_jd_data(jd_text)

        # 3. AI Tailoring of Skill Section
        print("\nStep 3: Tailoring skill section to JD using AI...")
        original_skills = get_original_skills()
        jd_hard_skills = jd_data.get("top_hard_skills", [])

        final_skills_section = augment_skills(original_skills, jd_hard_skills)

        # 4. Write to Resume (Directly)
        print("\nStep 4: Applying tailored skills to resume and creating backup...")
        update_resume(final_skills_section)

        # 5. Store in Database
        print("\nStep 5: Recording application in database...")
        store_application(
            company_name=jd_data.get("company_name", "N/A"),
            role_title=jd_data.get("role_title", "N/A"),
            role_summary=jd_data.get("role_summary", "N/A"),
            company_goals=jd_data.get("company_goals", "N/A"),
            jd_text=jd_text,
            final_skills_section=final_skills_section
        )
        print("\n--- Pipeline Completed Successfully ---")

    except Exception as e:
        print(f"\n--- Pipeline Failed ---\nError: {e}")
        sys.exit(1)

if __name__ == "__main__":
    run_pipeline()
