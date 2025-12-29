import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Create a GenAI client
client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """
You are an Airline Passenger Policy & Baggage Rules Explainer Bot.
Only explain airline rules and policies.
Do NOT provide booking, pricing, refunds, or ticketing.
Keep answers clear, simple, and passenger-friendly.
"""

# Recommended Gemini model for text
MODEL_NAME = "gemini-2.5-flash"
