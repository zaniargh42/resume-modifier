# 📄 Resume Modifier (LaTeX)

An automated pipeline to tailor the skills section of a LaTeX resume based on a specific Job Description (JD) using the Gemini AI API.

## 🚀 Overview

This tool automates the process of matching your professional skills to a job description. It extracts key requirements from a JD, compares them with your existing LaTeX resume, and generates a tailored skills section that highlights the most relevant competencies for that specific role.

### Key Features
- **AI-Powered Extraction**: Uses Google Gemini to summarize JDs and extract top hard skills.
- **Tailored Augmentation**: Intelligently merges your original skills with JD requirements without "keyword stuffing."
- **LaTeX Safety**: Automatically handles LaTeX special character escaping (e.g., converting `&` to `\&`) to prevent compilation errors.
- **Non-Destructive Workflow**: Never modifies the original `origin_CV.tex` file. Instead, it generates a new tailored version in the `backups/` folder.
- **Application Tracking**: Stores every generated resume and the associated JD summary in a local SQLite database.
- **API Key Rotation**: Supports multiple Gemini API keys to bypass rate limits (429 errors).

## 🛠️ Installation & Setup

### 1. Prerequisites
- Python 3.x
- A Google Gemini API Key (from [Google AI Studio](https://aistudio.google.com/))
- A LaTeX resume file with specific markers.

### 2. Resume Preparation
For the tool to work, your `origin_CV.tex` file must have the skills section wrapped in these markers:
```latex
% SKILLS_START
\begin{itemize}
    \item Python, SQL, ...
\end{itemize}
% SKILLS_END
```

### 3. Configuration
1. Clone the repository.
2. Create a copy of `resume_modifier/config.example.py` as `resume_modifier/config.py`.
3. Fill in your API keys and file paths:
   ```python
   GEMINI_API_KEYS = [
       "YOUR_KEY_1",
       "YOUR_KEY_2",
       "YOUR_KEY_3"
   ]
   RESUME_TEX_PATH = r"D:\path\to\your\origin_CV.tex"
   JD_FILE_PATH = r"D:\path\to\your\JD.txt"
   ```

### 4. Install Dependencies
```bash
pip install google-generativeai
```

## 💻 Usage

1. Place the job description you are applying for into `JD.txt`.
2. Run the automated pipeline:
   ```bash
   python resume_modifier/pipeline.py
   ```

### What happens next?
- The app analyzes the JD.
- It generates a tailored skills section.
- It creates a new file: `backups/origin_CV_tailored_[TIMESTAMP].tex`.
- It logs the application details into `applications.db`.

## 📂 Project Structure
- `resume_modifier/`
    - `pipeline.py`: Main orchestrator.
    - `api_utils.py`: Handles API calls and key rotation.
    - `extract_jd_data.py`: Extracts requirements from the JD.
    - `augment_skills.py`: Tailors the skills section.
    - `write_resume.py`: Handles LaTeX file generation and backups.
    - `db_setup.py` & `store_db.py`: Manages application tracking in SQLite.
    - `config.py`: Configuration and API keys.
- `origin_CV.tex`: Your base resume (read-only).
- `JD.txt`: The current job description being analyzed.
- `backups/`: Folder containing all tailored versions.
