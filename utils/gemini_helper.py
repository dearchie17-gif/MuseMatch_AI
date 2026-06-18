"""
utils/gemini_helper.py
Handles all communication with the Google Gemini API.
Keeps API logic separate from UI logic (clean architecture).
"""

import os
import google.generativeai as genai
from dotenv import load_dotenv
from pathlib import Path

env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)


def get_api_key() -> str:
    """
    Reads the Gemini API key from environment variables.
    Never hardcode API keys — always use .env or secrets.
    """
    key = os.getenv("GEMINI_API_KEY", "")
    if not key:
        raise EnvironmentError(
            "GEMINI_API_KEY not found! "
            "Please set it in your .env file or Streamlit secrets."
        )
    return key


def configure_gemini():
    """
    Configures the Gemini client with the API key.
    Call this once at the start of any feature that uses Gemini.
    """
    api_key = get_api_key()
    genai.configure(api_key=api_key)


def call_gemini(prompt: str, temperature: float = 0.7, max_tokens: int = 2048) -> str:
    """
    Sends a prompt to Gemini and returns the text response.

    Args:
        prompt      : The instruction/question for the AI.
        temperature : Creativity level (0 = factual, 1 = creative).
        max_tokens  : Maximum length of the response.

    Returns:
        The AI-generated text as a string.
    """
    configure_gemini()

    generation_config = genai.types.GenerationConfig(
        temperature=temperature,
        max_output_tokens=max_tokens,
    )

    model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config,
)

    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"⚠️ Gemini API Error: {str(e)}"


# ─── Prompt Templates ────────────────────────────────────────────────────────

def situation_analysis_prompt(situation: str) -> str:
    return f"""
You are MuseMatch AI, an expert music therapist and cultural music expert.

A user has shared this life situation:
"{situation}"

Your task:
1. Detect the PRIMARY EMOTION (one word).
2. Detect the SECONDARY EMOTION (one word).
3. Summarize the EMOTIONAL CONTEXT in 1-2 sentences.

Then recommend exactly:
- 3 Bollywood Songs
- 3 Hollywood Songs
- 3 Bengali Songs

For each song, provide:
- Song Name
- Artist
- Year (approximate)
- Why it fits this situation (1-2 sentences)

Format your response EXACTLY like this:

PRIMARY EMOTION: [emotion]
SECONDARY EMOTION: [emotion]
CONTEXT: [1-2 sentence context]

BOLLYWOOD SONGS:
1. [Song Name] - [Artist] ([Year])
   WHY: [reason]
2. [Song Name] - [Artist] ([Year])
   WHY: [reason]
3. [Song Name] - [Artist] ([Year])
   WHY: [reason]

HOLLYWOOD SONGS:
1. [Song Name] - [Artist] ([Year])
   WHY: [reason]
2. [Song Name] - [Artist] ([Year])
   WHY: [reason]
3. [Song Name] - [Artist] ([Year])
   WHY: [reason]

BENGALI SONGS:
1. [Song Name] - [Artist] ([Year])
   WHY: [reason]
2. [Song Name] - [Artist] ([Year])
   WHY: [reason]
3. [Song Name] - [Artist] ([Year])
   WHY: [reason]

Be genuine, culturally sensitive, and music-therapy aware.
"""


def mood_playlist_prompt(mood: str) -> str:
    return f"""
You are MuseMatch AI, a music curation expert.

Generate a mood-based playlist for the mood: "{mood}"

Provide:
- ENERGY LEVEL: (Low / Medium / High)
- EMOTIONAL TONE: (1 sentence describing the emotional quality)
- LISTENING CONTEXT: (Best time/situation to listen)

Then list exactly 5 songs each for:
- Bollywood
- Hollywood
- Bengali

For each song:
- Song Name - Artist (Year)

Format EXACTLY like this:

ENERGY LEVEL: [Low/Medium/High]
EMOTIONAL TONE: [sentence]
LISTENING CONTEXT: [sentence]

BOLLYWOOD PLAYLIST:
1. [Song] - [Artist] ([Year])
2. [Song] - [Artist] ([Year])
3. [Song] - [Artist] ([Year])
4. [Song] - [Artist] ([Year])
5. [Song] - [Artist] ([Year])

HOLLYWOOD PLAYLIST:
1. [Song] - [Artist] ([Year])
2. [Song] - [Artist] ([Year])
3. [Song] - [Artist] ([Year])
4. [Song] - [Artist] ([Year])
5. [Song] - [Artist] ([Year])

BENGALI PLAYLIST:
1. [Song] - [Artist] ([Year])
2. [Song] - [Artist] ([Year])
3. [Song] - [Artist] ([Year])
4. [Song] - [Artist] ([Year])
5. [Song] - [Artist] ([Year])

Use real, popular songs. Be culturally accurate.
"""


def lyric_generator_prompt(song_reference: str, theme: str) -> str:
    return f"""
You are MuseMatch AI, a creative lyricist and songwriter.

Create COMPLETELY ORIGINAL song lyrics inspired by the emotional style of "{song_reference}" 
but written on the theme of: "{theme}"

STRICT RULES:
- Do NOT copy any existing lyrics.
- Take only the emotional feel and melodic vibe as inspiration.
- All words must be 100% original.
- Write in a mix of Hindi and English (Hinglish) to match Bollywood style.

Structure:
[VERSE 1] - 4 lines
[CHORUS]  - 4 lines (catchy, emotional peak)
[VERSE 2] - 4 lines
[BRIDGE]  - 2-4 lines (emotional turn or climax)

After the lyrics, add:
MOOD: [one word]
TEMPO: [Slow / Medium / Fast]
INSTRUMENTS: [3-4 suggested instruments]

Begin now. Write beautiful, heartfelt, original lyrics.
"""
