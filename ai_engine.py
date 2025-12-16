import os
import google.generativeai as genai
from dotenv import load_dotenv

# 1. SETUP: Load environment variables
load_dotenv()

# 2. CONFIGURATION: Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("⚠️  WARNING: No Gemini API Key found. Check your .env file.")
else:
    genai.configure(api_key=api_key)

def extract_dates(text):
    """
    Sends the text to Google Gemini to find due dates.
    """
    if not api_key:
        return "ERROR: Missing API Key. Please add GEMINI_API_KEY to your .env file."

    print("⏳ Sending data to Gemini...")

    try:
        # 3. Initialize the Model
        model = genai.GenerativeModel('models/gemini-2.0-flash')

        # 4. The Prompt Engineering
        # We wrap the syllabus text in a strict instruction
        prompt = f"""
        You are a strict assistant for a university student.
        Read the following syllabus text and extract ONLY the assignments, exams, and their due dates.
        
        Format the output as a clean bulleted list.
        If there are no dates found, simply say "No due dates found in this text."
        
        SYLLABUS TEXT:
        {text}
        """

        # 5. Generate Content
        response = model.generate_content(prompt)
        
        # 6. Extract the text result
        return response.text

    except Exception as e:
        return f"Error contacting Gemini: {e}"

# --- Test Block ---
if __name__ == "__main__":
    # Test it directly without running the server
    test_text = "Midterm Exam will be on October 12th."
    print(extract_dates(test_text))