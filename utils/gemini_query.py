import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load .env file
load_dotenv()

# Configure Google Gemini API
genai.configure(api_key=os.environ.get("GOOGLE_API_KEY"))

# Select Gemini model
model = genai.GenerativeModel("models/gemini-1.5-flash")

def query_gemini(transcript: str, question: str) -> str:
    """
    Query Gemini API with a transcript and question.
    If question is empty, return full transcript.
    """
    if not question.strip():
        return transcript

    prompt = f"""You are an intelligent assistant. Based on the following video transcript, answer the question accurately.

Transcript:
\"\"\"
{transcript}
\"\"\"

Question: {question}
Answer:"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Gemini API Error: {str(e)}"
