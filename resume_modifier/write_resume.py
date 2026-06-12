import datetime
import os
from pathlib import Path
from config import RESUME_TEX_PATH, BACKUP_FOLDER

def update_resume(new_skills_section):
    """Creates a tailored version of the resume in the backup folder without modifying the original."""
    try:
        with open(RESUME_TEX_PATH, 'r', encoding='utf-8') as f:
            resume_content = f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"Resume file not found: {RESUME_TEX_PATH}")

    start_marker = "% SKILLS_START"
    end_marker = "% SKILLS_END"

    if start_marker not in resume_content or end_marker not in resume_content:
        raise ValueError(
            f"Skills markers not found in resume file.\n"
            f"Please add these lines around your Skills section:\n"
            f"{start_marker}\n[Your Skills section]\n{end_marker}"
        )

    # Ensure backup directory exists
    os.makedirs(BACKUP_FOLDER, exist_ok=True)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    resume_filename = Path(RESUME_TEX_PATH).name
    # This will be the tailored resume file
    tailored_filename = resume_filename.replace(".tex", f"_tailored_{timestamp}.tex")
    tailored_path = os.path.join(BACKUP_FOLDER, tailored_filename)

    start_idx = resume_content.find(start_marker)
    end_idx = resume_content.find(end_marker) + len(end_marker)

    # Create the modified content in memory
    modified_content = resume_content[:start_idx] + new_skills_section + resume_content[end_idx:]

    try:
        # Save the modified content directly to the new tailored file
        # This ensures origin_CV.tex is NEVER modified
        with open(tailored_path, 'w', encoding='utf-8') as f:
            f.write(modified_content)

        print(f"Tailored resume created: {tailored_path}")
        print(f"Original resume preserved: {RESUME_TEX_PATH}")
        return tailored_path
    except Exception as e:
        print(f"Error writing tailored resume file: {e}")
        raise

if __name__ == "__main__":
    # Example usage:
    # update_resume("% SKILLS_START\nTest Skills\n% SKILLS_END")
    pass
