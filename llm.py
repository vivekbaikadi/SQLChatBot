from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def generate_sql(question, schema):
    prompt = f"""
You are an expert MySQL assistant.

Database Schema:
{schema}

Generate ONLY a valid MySQL SELECT query.
Do not include markdown, explanations, or code fences.
Never generate INSERT, UPDATE, DELETE, DROP, ALTER, CREATE, or TRUNCATE.

Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text.strip()