# Resume Modifier — Project Tasks

## Project Overview
Build a Python-based Jupyter Notebook application that automates tailoring LaTeX resumes to specific job descriptions using the Gemini API and SQLite for tracking.

---

## Core Development Tasks

### 1. Project Setup
- [ ] Create Jupyter notebook with proper structure (9 cells as specified in PRD)
- [ ] Set up Imports cell with all required libraries (google-generativeai, sqlite3, json, shutil, datetime, pathlib)
- [ ] Set up Configuration cell with 5 configurable variables:
  - JD_FILE_PATH — path to job description .txt file
  - RESUME_TEX_PATH — path to LaTeX resume .tex file
  - DB_PATH — path to SQLite .db file
  - GEMINI_API_KEY — Gemini API credentials
  - GEMINI_MODEL — model name (e.g., "gemini-1.5-pro")

### 2. Database Infrastructure
- [ ] Create Database Setup cell with `CREATE TABLE IF NOT EXISTS` logic
- [ ] Table schema: id, company_name, role_title, date, job_description, final_skills_section

### 3. Step 1: Read Job Description
- [ ] Read job description from configurable .txt file path
- [ ] Error handling: FileNotFoundError if missing, ValueError if empty
- [ ] Output: jd_text string variable

### 4. Step 2: Extract JD Data via Gemini API
- [ ] Send prompt to Gemini API to extract structured JD data
- [ ] Return JSON with: hard_skills, soft_skills, company_name, role_title, goals_and_requirements
- [ ] Parse JSON response with json.loads() and validate
- [ ] Error handling: handle API failures, invalid JSON responses
- [ ] Output: jd_data dict with parsed fields
- [ ] Pretty-print extracted JSON for user visibility

### 5. Step 3: Generate Augmented Skills Section
- [ ] Read original resume .tex file
- [ ] Extract Skills section between % SKILLS_START and % SKILLS_END markers
- [ ] Send second Gemini API request with:
  - Original Skills section content
  - Extracted hard_skills from JD
  - Instructions for natural, contextual augmentation (no keyword stuffing)
  - Instruction to preserve LaTeX formatting
- [ ] Return only the updated Skills LaTeX content
- [ ] Error handling: missing markers, file not found
- [ ] Output: new_skills_section string

### 6. Step 4: User Approval
- [ ] Display proposed Skills section in notebook output
- [ ] Prompt user for approval: "Do you approve this updated Skills section? (yes/no):"
- [ ] Accept yes/no (case-insensitive)
- [ ] Max 3 retries on invalid input
- [ ] Halt without writing if user declines
- [ ] Output: approved boolean

### 7. Step 5: Write Augmented Skills to Resume
- [ ] Create timestamped backup of original .tex file (e.g., resume_backup_20260608_143022.tex)
- [ ] Replace content between % SKILLS_START and % SKILLS_END markers
- [ ] Write modified content back to RESUME_TEX_PATH
- [ ] Print confirmation message with backup file path
- [ ] Output: modified .tex file on disk

### 8. Step 6: Store Record in SQLite Database
- [ ] Connect to SQLite database at DB_PATH
- [ ] Insert new row with: company_name, role_title, date, job_description, final_skills_section
- [ ] Print confirmation with inserted row ID
- [ ] Error handling: database not found, connection issues
- [ ] Output: new record in applications table

### 9. Error Handling (All Scenarios)
- [ ] JD file not found → FileNotFoundError
- [ ] JD file empty → ValueError
- [ ] Gemini API call fails → Print error with status/reason
- [ ] Gemini returns invalid JSON → Print raw response for debugging
- [ ] Resume .tex file not found → FileNotFoundError
- [ ] Skills markers not found in .tex → ValueError with setup instructions
- [ ] User declines approval → Cancellation message, halt without writes
- [ ] Database not found → FileNotFoundError with setup instructions

### 10. Documentation & Setup
- [ ] Document .tex file marker convention (% SKILLS_START and % SKILLS_END)
- [ ] Create setup instructions for resume file preparation
- [ ] Document configuration variable setup
- [ ] Add markdown cells with instructions in the notebook

### 11. Testing & Validation
- [ ] Test complete workflow end-to-end with sample job description and resume
- [ ] Verify Gemini API integration returns properly formatted JSON
- [ ] Validate LaTeX formatting is preserved in augmented skills
- [ ] Test user approval workflow (yes/no paths)
- [ ] Verify backup creation and file modification
- [ ] Verify database record insertion
- [ ] Test all error scenarios

---

## Dependencies
```bash
pip install google-generativeai
# sqlite3, json, shutil, datetime, pathlib are stdlib
```

---

## Notebook Structure (In Order)
1. **Imports** — all library imports
2. **Configuration** — all user variables
3. **Database Setup** — idempotent CREATE TABLE IF NOT EXISTS
4. **Step 1: Read JD**
5. **Step 2: Extract JD Data (Gemini)**
6. **Step 3: Generate Augmented Skills (Gemini)**
7. **Step 4: User Approval**
8. **Step 5: Write to .tex**
9. **Step 6: Store to Database**

---

## Key Design Principles
- User stays in control with explicit approval step before file modification
- Natural skill augmentation — not keyword stuffing
- Persistent, queryable record of all applications
- LaTeX formatting preserved throughout
- Comprehensive error handling with descriptive messages
- Timestamped backups before any file modification
