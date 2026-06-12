# Product Requirements Document
## Resume Modifier — Jupyter/Python Application

**Version:** 1.0  
**Status:** Draft  
**Last Updated:** 2026-06-08

---

## 1. Overview

### 1.1 Purpose
Resume Modifier is a Python-based Jupyter Notebook application that automates the tailoring of a LaTeX resume to a specific job description (JD). It uses the Gemini API to extract structured requirements from a JD, intelligently augments the resume's skill section, and stores all records in a local SQLite database for tracking.

### 1.2 Goals
- Reduce manual effort in customizing resumes per job application.
- Ensure skill sections are naturally augmented — not keyword-stuffed.
- Keep the user in control with an explicit approval step before any file is modified.
- Build a persistent, queryable record of all applications over time.

### 1.3 Non-Goals
- This version does not modify any resume section other than the Skills section.
- This version does not auto-submit applications or integrate with job boards.
- This version does not support resume formats other than `.tex`.

---

## 2. User

**Primary user:** A job seeker who maintains their resume in LaTeX and applies to multiple roles, wanting a faster and smarter way to tailor the skills section per role without manually editing the `.tex` file each time.

**Assumed technical level:** Comfortable running Python/Jupyter notebooks; not necessarily a developer.

---

## 3. System Architecture

```
[JD Text File]
      │
      ▼
[Step 1] Read JD from .txt file
      │
      ▼
[Step 2] Gemini API — Extract structured JD data → JSON
      │
      ▼
[Step 3] Gemini API — Generate augmented Skills section
         (uses original resume Skills + extracted hard skills)
      │
      ▼
[Step 4] User Approval (CLI prompt in notebook)
      │
   ┌──┴──┐
  Yes    No → Abort / Retry
   │
   ▼
[Step 5] Write augmented Skills section → .tex resume file
      │
      ▼
[Step 6] Store record → SQLite database
```

---

## 4. Detailed Requirements

---

### Step 1 — Read Job Description from File

**Input:** A plain-text `.txt` file containing the full job description.

**Behavior:**
- The file path must be configurable at the top of the notebook (a clearly labeled variable, e.g., `JD_FILE_PATH`).
- The application reads the entire file contents into a string variable.
- If the file is not found or is empty, raise a descriptive error and halt execution.

**Output:** A string variable `jd_text` containing the full JD.

---

### Step 2 — Extract JD Data via Gemini API

**Input:** `jd_text` from Step 1.

**Behavior:**
- Send a prompt to the Gemini API instructing it to analyze the JD and return a **strictly valid JSON object** with the following structure:

```json
{
  "hard_skills": ["Python", "SQL", "Docker"],
  "soft_skills": ["communication", "teamwork"],
  "company_name": "Acme Corp",
  "role_title": "Data Engineer",
  "goals_and_requirements": [
    "Build scalable data pipelines",
    "Collaborate with cross-functional teams"
  ]
}
```

- The prompt must explicitly instruct the model to return **only JSON** with no markdown fences, preamble, or explanation.
- Parse the response using `json.loads()`. If parsing fails, raise a descriptive error and halt.
- Pretty-print the extracted JSON in the notebook output for user visibility.

**Configuration variables (at top of notebook):**
- `GEMINI_API_KEY`
- `GEMINI_MODEL` (e.g., `"gemini-1.5-pro"`)

**Output:** A Python dict `jd_data` containing the parsed fields above.

---

### Step 3 — Generate Augmented Skills Section via Gemini API

**Input:**
- `jd_data["hard_skills"]` — list of hard skills from Step 2.
- The original Skills section extracted from the `.tex` resume (read from file as a raw string).

**Behavior:**
- Read the original `.tex` resume file and extract the Skills section. The Skills section boundary should be identified by configurable LaTeX markers (e.g., `% SKILLS_START` and `% SKILLS_END` comments in the `.tex` file).
- Send a second Gemini API request with a prompt that:
  - Provides the original Skills section content.
  - Provides the extracted hard skills from the JD.
  - Instructs the model to add the missing relevant skills **naturally and contextually** — without duplicating existing skills or making the section read like a keyword dump.
  - Instructs the model to preserve the existing LaTeX formatting of the section.
  - Returns **only** the updated Skills section LaTeX content, no explanation.
- Display the proposed new Skills section in the notebook output.

**Output:** A string `new_skills_section` containing the augmented LaTeX skills block.

---

### Step 4 — User Approval

**Input:** `new_skills_section` from Step 3.

**Behavior:**
- Display the proposed Skills section clearly in the notebook cell output.
- Prompt the user for approval via `input()`:
  ```
  Do you approve this updated Skills section? (yes/no):
  ```
- If the user enters `yes` (case-insensitive): proceed to Step 5.
- If the user enters `no`: print a cancellation message and halt — **do not modify any file or write to the database**.
- Any other input: re-prompt until a valid answer is given (max 3 retries, then halt with a message).

**Output:** Boolean `approved`.

---

### Step 5 — Write Augmented Skills Section to `.tex` Resume

**Input:**
- `new_skills_section` from Step 3.
- The path to the `.tex` resume file (configurable variable `RESUME_TEX_PATH`).

**Behavior:**
- Before modifying the file, create a timestamped backup copy of the original `.tex` file in the same directory (e.g., `resume_backup_20260608_143022.tex`).
- Replace the content between the `% SKILLS_START` and `% SKILLS_END` markers in the `.tex` file with `new_skills_section`.
- Write the modified content back to `RESUME_TEX_PATH`.
- Print a confirmation message including the backup file path.

**Output:** Modified `.tex` file on disk. Confirmation message in notebook.

---

### Step 6 — Store Record in SQLite Database

**Input:**
- `jd_text` — full original job description.
- `new_skills_section` — the approved, written skills section (represents the final tailored resume state).
- `jd_data["company_name"]` — company name.
- `jd_data["role_title"]` — role/position title.
- Current date.

**Behavior:**
- Connect to the SQLite database at a configurable path (`DB_PATH`).
- The database schema is expected to already exist (created separately). The target table schema is:

```sql
CREATE TABLE IF NOT EXISTS applications (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name TEXT NOT NULL,
    role_title TEXT,
    date TEXT NOT NULL,
    job_description TEXT NOT NULL,
    final_skills_section TEXT NOT NULL
);
```

- Insert a new row with the above fields.
- Print a confirmation message with the inserted row ID.

**Output:** New record in the SQLite `applications` table.

---

## 5. Configuration Reference

All user-configurable values must be defined in a single **"Configuration" cell** at the top of the notebook:

| Variable | Type | Description |
|---|---|---|
| `JD_FILE_PATH` | `str` | Path to the `.txt` job description file |
| `RESUME_TEX_PATH` | `str` | Path to the LaTeX resume `.tex` file |
| `DB_PATH` | `str` | Path to the SQLite `.db` file |
| `GEMINI_API_KEY` | `str` | Gemini API key |
| `GEMINI_MODEL` | `str` | Gemini model name (e.g. `"gemini-1.5-pro"`) |

---

## 6. Resume `.tex` File Convention

The Skills section in the `.tex` resume must be wrapped with the following marker comments so the application can locate and replace it:

```latex
% SKILLS_START
\section*{Skills}
\begin{itemize}
  \item \textbf{Languages:} Python, SQL, Bash
  ...
\end{itemize}
% SKILLS_END
```

This convention must be documented in the notebook as a setup instruction.

---

## 7. Database Setup

A separate notebook cell (or standalone script) must create the SQLite database and table before first use:

```python
import sqlite3

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS applications (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company_name TEXT NOT NULL,
        role_title TEXT,
        date TEXT NOT NULL,
        job_description TEXT NOT NULL,
        final_skills_section TEXT NOT NULL
    )
""")
conn.commit()
conn.close()
print("Database ready.")
```

---

## 8. Error Handling

| Scenario | Behavior |
|---|---|
| JD file not found | Raise `FileNotFoundError` with the path; halt |
| JD file is empty | Raise `ValueError`; halt |
| Gemini API call fails | Print error message with status code/reason; halt |
| Gemini returns invalid JSON (Step 2) | Print raw response for debugging; halt |
| `.tex` resume file not found | Raise `FileNotFoundError`; halt |
| Skills markers not found in `.tex` | Raise `ValueError` with instructions to add markers; halt |
| User declines approval (Step 4) | Print cancellation message; halt without any writes |
| Database not found | Raise `FileNotFoundError` with setup instructions; halt |

---

## 9. Notebook Structure

The notebook must be organized into clearly labelled cells in this order:

1. **Imports** — all library imports
2. **Configuration** — all user variables
3. **Database Setup** — idempotent `CREATE TABLE IF NOT EXISTS`
4. **Step 1: Read JD**
5. **Step 2: Extract JD Data (Gemini)**
6. **Step 3: Generate Augmented Skills (Gemini)**
7. **Step 4: User Approval**
8. **Step 5: Write to .tex**
9. **Step 6: Store to Database**

---

## 10. Dependencies

```
google-generativeai    # Gemini API client
sqlite3                # stdlib, no install needed
json                   # stdlib
shutil                 # stdlib (for backup)
datetime               # stdlib
pathlib                # stdlib
```

Install command to include in the notebook:
```bash
pip install google-generativeai
```

---

## 11. Out of Scope (Future Considerations)

- Modifying sections other than Skills (e.g., Summary, Experience bullet points).
- Support for `.docx` resume format.
- A GUI or web interface.
- Diffing the old vs. new Skills section side by side.
- Multi-model support (OpenAI, Claude, etc.).
- Exporting the database to CSV/PDF application log.