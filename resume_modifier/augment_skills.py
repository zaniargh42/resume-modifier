import json
import re
from config import RESUME_TEX_PATH
from api_utils import call_gemini_with_rotation

def get_original_skills():
    """Extracts the skills section from the LaTeX resume."""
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

    start_idx = resume_content.find(start_marker)
    end_idx = resume_content.find(end_marker) + len(end_marker)
    return resume_content[start_idx:end_idx]

def augment_skills(original_skills, jd_hard_skills):
    """Uses Gemini to augment the original skills based on JD hard skills with key rotation."""

    prompt = f"""You are a resume expert. I will provide:
1. The original Skills section from a resume (including markers)
2. Key hard skills extracted from a job description

Augment the original Skills section by adding the most relevant missing hard skills naturally and contextually, without duplicating existing skills or keyword stuffing.

CRITICAL: Preserve the LaTeX formatting exactly. All special LaTeX characters must be escaped. Specifically, ensure that any ampersands (&) are written as \\&.

Original Skills Section:
{original_skills}

Hard Skills from Job Description:
{json.dumps(jd_hard_skills)}

Return ONLY the updated LaTeX content that should go BETWEEN the % SKILLS_START and % SKILLS_END markers. Do NOT include the markers themselves in your response, and do not provide any explanation."""

    try:
        inner_content = call_gemini_with_rotation(prompt)

        # Safety fix for unescaped ampersands
        inner_content = re.sub(r'(?<!\\)&', r'\&', inner_content)

        # Wrap the AI response with the markers to ensure the file is "correct"
        full_section = f"% SKILLS_START\n{inner_content}\n% SKILLS_END"

        return full_section
    except Exception as e:
        print(f"Error augmenting skills: {e}")
        raise

if __name__ == "__main__":
    print(get_original_skills())
