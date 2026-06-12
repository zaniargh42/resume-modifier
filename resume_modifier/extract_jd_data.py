import json
from config import GEMINI_MODEL
from api_utils import call_gemini_with_rotation

def extract_jd_data(jd_text):
    """Extracts structured data from the JD using the Gemini API with key rotation."""

    prompt = f"""Analyze the following job description and extract structured data. Return ONLY valid JSON with no markdown, preamble, or explanation.

Job Description:
{jd_text}

Return JSON with this exact structure:
{{
  "top_hard_skills": [list of exactly 10 most important technical skills],
  "soft_skills": [list of soft skills],
  "company_name": "company name",
  "role_title": "job title",
  "role_summary": "a concise summary of the role's core purpose and responsibilities",
  "company_goals": "a summary of the company's goals, mission and what they are trying to achieve",
  "goals_and_requirements": [list of key requirements]
}}

Return ONLY the JSON, nothing else."""

    try:
        print("Sending request to model for JD extraction...")
        response_text = call_gemini_with_rotation(prompt)
        print("Response received. Parsing JSON...")

        # Robustly extract JSON content if it's wrapped in markdown blocks
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()

        jd_data = json.loads(response_text)
        print("Successfully extracted JD Data:")
        print(json.dumps(jd_data, indent=2))
        return jd_data
    except json.JSONDecodeError:
        print("Raw API response (failed to parse as JSON):")
        print(response_text if 'response_text' in locals() else "No response text available")
        raise ValueError("Gemini API returned invalid JSON")
    except Exception as e:
        print(f"Error extracting JD data: {e}")
        raise

if __name__ == "__main__":
    import read_jd
    text = read_jd.read_job_description()
    print(extract_jd_data(text))
