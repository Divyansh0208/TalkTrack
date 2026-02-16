import google.generativeai as genai
from datetime import datetime


def generate_summary(transcript: str, api_key: str) -> str:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
You are an AI meeting assistant.

Create a concise meeting summary in plain text.
- No markdown
- No special symbols
- Use short bullet points with hyphens
- Focus on key discussions and outcomes

Transcript:
{transcript}
"""

    response = model.generate_content(prompt)
    return response.text.strip()


def generate_mom(transcript: str, api_key: str) -> str:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-pro")

    today = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
You are an AI assistant generating Minutes of Meeting.

Create a professional MOM in plain text.
- No markdown or symbols
- Use clear section titles
- Use hyphen bullet points
- Fill missing details logically

Include:
Meeting Objective
Key Discussions
Decisions
Action Items
Next Steps

Date: {today}

Transcript:
{transcript}
"""

    response = model.generate_content(prompt)
    return response.text.strip()
