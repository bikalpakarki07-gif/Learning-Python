import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError(
        "Set the GEMINI_API_KEY environment variable before running this program."
    )

client = genai.Client(api_key=api_key)

TRIAGE_PROMPT = """You are a symptom triage assistant,
NOT a doctor. Classify urgency as LOW / MEDIUM / HIGH /
EMERGENCY, and always include a diagnosis disclaimer."""
def triage(symptom_description):
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=symptom_description,
        config=types.GenerateContentConfig(
            
            system_instruction=TRIAGE_PROMPT))
    return response.text

print(triage("hi, i'am feeling dizzy from yestarday"))