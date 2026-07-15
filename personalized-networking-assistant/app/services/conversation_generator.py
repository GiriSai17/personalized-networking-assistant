from app.services.gemini_client import generate_text
import re


def generate_starters(themes, interests, bio):
    prompt = f"""
You are an AI-powered Personalized Networking Assistant.

User Profile:
{bio}

User Interests:
{", ".join(interests)}

Event Themes:
{", ".join(themes)}

Task:
Generate EXACTLY 3 personalized networking questions.

Rules:
- Use the user's bio if provided.
- Use the user's interests if provided.
- If bio or interests are empty, still generate good questions.
- Questions should sound natural.
- Suitable for professional networking events.
- Avoid generic questions.
- Return exactly 3 questions.
- Return only the questions, one per line.
"""

    response = generate_text(prompt)

    starters = []

    for line in response.split("\n"):
        line = line.strip()

        if not line:
            continue

        line = re.sub(r"^\d+\.\s*", "", line)
        line = re.sub(r"^-\s*", "", line)

        if line:
            starters.append(line)

    return starters[:3]