from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found.")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.1-flash-lite"


def generate_text(prompt):
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents=prompt,
        )

        return response.text or ""

    except Exception as e:
        print(f"Gemini Error: {e}")
        raise