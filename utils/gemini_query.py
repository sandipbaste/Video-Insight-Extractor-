
import google.generativeai as genai

genai.configure(api_key="AIzaSyBiN-FV5ED8n2KPhEJcCQ-8E4jrQgoGwqo")

model = genai.GenerativeModel("models/gemini-1.5-flash")

def query_gemini(transcript: str, question: str) -> str:
    prompt = f"""You are an intelligent assistant. Based on the following video transcript, answer the question accurately. And if the question is empty or string return full transcription
    - dont send {question} in output 

Transcript:
\"\"\"
{transcript}
\"\"\"


Answer:"""

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Gemini API Error: {str(e)}"
