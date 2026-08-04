"""
Handles all communication with the Gemini API.

This should be the ONLY file in the project that directly
interacts with Gemini.
"""

import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from config import MODEL_NAME, TEMPERATURE

# ----------------------------------------------------------
# Load environment variables
# ----------------------------------------------------------

load_dotenv()

# ----------------------------------------------------------
# Create Gemini Client
# ----------------------------------------------------------

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# ----------------------------------------------------------
# Generate Response
# ----------------------------------------------------------

def generate_response(
    prompt: str,
    temperature: float | None = None
) -> str:
    """
    Send a prompt to Gemini and return the generated response.

    Args:
        prompt: The complete prompt to send to Gemini.
        temperature: Optional override for generation temperature.

    Returns:
        Gemini response as a clean string.
    """

    if temperature is None:
        temperature = TEMPERATURE

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature
        )
    )

    return response.text.strip()