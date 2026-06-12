# Configuration template for Resume Modifier
# Copy this file to config.py and fill in your details

# Path to the text file containing the job description
JD_FILE_PATH = r"C:\Path\To\Your\JD.txt"

# Path to your original LaTeX resume file
RESUME_TEX_PATH = r"C:\Path\To\Your\origin_CV.tex"

# Path to the temporary edit file (used for manual tweaks if enabled)
SKILLS_EDIT_PATH = r"C:\Path\To\Your\skills_to_edit.tex"

# Folder where tailored resumes will be saved
BACKUP_FOLDER = r"C:\Path\To\Your\backups"

# Path to the SQLite database for application tracking
DB_PATH = r"C:\Path\To\Your\applications.db"

# API Keys for Rotation (Add your keys here)
GEMINI_API_KEYS = [
    "YOUR_GEMINI_API_KEY_1",
    "YOUR_GEMINI_API_KEY_2",
    "YOUR_GEMINI_API_KEY_3"
]

# Gemini Model version
GEMINI_MODEL = "gemini-flash-latest"
