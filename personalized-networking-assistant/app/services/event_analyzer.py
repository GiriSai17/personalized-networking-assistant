from app.services.gemini_client import generate_text
import json


def analyze_event(text):
    prompt = f"""
You are an expert event analyzer.

Analyze the following networking event description and extract
the main professional themes.

Rules:
- Return ONLY a JSON array.
- Include between 3 and 5 themes.
- Themes should be short and professional.

Example:
[
    "Artificial Intelligence",
    "Healthcare",
    "Cloud Computing"
]

Event Description:
{text}
"""

    response = generate_text(prompt).strip()

    response = response.replace("```json", "")
    response = response.replace("```", "")
    response = response.strip()

    try:
        themes = json.loads(response)

        if not isinstance(themes, list):
            themes = [str(themes)]

    except Exception:
        themes = [response]

    return themes