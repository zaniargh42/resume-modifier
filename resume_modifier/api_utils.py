import google.generativeai as genai
from config import GEMINI_API_KEYS, GEMINI_MODEL

def call_gemini_with_rotation(prompt):
    """
    Sends a prompt to the Gemini API and automatically rotates API keys
    if a 429 (Too Many Requests) error occurs.
    """
    for i, api_key in enumerate(GEMINI_API_KEYS):
        try:
            print(f"Using API key {i+1}/{len(GEMINI_API_KEYS)}...")
            genai.configure(api_key=api_key)
            model = genai.GenerativeModel(GEMINI_MODEL)
            response = model.generate_content(prompt)

            if not response or not response.text:
                raise ValueError("Gemini API returned an empty response.")

            return response.text.strip()

        except Exception as e:
            # Check if it's a 429 error (Rate Limit)
            error_msg = str(e).lower()
            if "429" in error_msg or "quota" in error_msg or "rate limit" in error_msg:
                print(f"API Key {i+1} hit rate limit (429). Rotating to next key...")
                continue
            else:
                # For other errors (400, 500, etc.), we probably shouldn't just rotate
                print(f"Non-recoverable API error: {e}")
                raise e

    raise RuntimeError("All provided Gemini API keys have hit their rate limits.")
