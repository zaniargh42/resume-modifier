from config import JD_FILE_PATH

def read_job_description():
    """Reads the job description from the configured text file."""
    try:
        with open(JD_FILE_PATH, 'r', encoding='utf-8') as f:
            jd_text = f.read()

        if not jd_text.strip():
            raise ValueError("Job description file is empty.")

        print(f"Job description loaded: {len(jd_text)} characters")
        return jd_text
    except FileNotFoundError:
        raise FileNotFoundError(f"Job description file not found: {JD_FILE_PATH}")

if __name__ == "__main__":
    print(read_job_description())
