import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.0-flash")

def call_llm(prompt: str) -> str:
    """Call Gemini LLM with a prompt and return text response."""
    response = model.generate_content(prompt)
    return response.text.strip()
