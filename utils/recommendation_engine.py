"""
utils/recommendation_engine.py
Handles song recommendations using the local songs.csv dataset.
This acts as a fallback when the AI response needs to be supplemented
with real song data, and also provides filtering/searching utilities.
"""

import pandas as pd
import os

# Path to the dataset
DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "songs.csv")


def load_songs() -> pd.DataFrame:
    """
    Loads the songs dataset from CSV.
    Returns an empty DataFrame if file not found.
    """
    try:
        df = pd.read_csv(DATA_PATH)
        # Normalize column values
        df["language"] = df["language"].str.strip().str.lower()
        df["mood"]     = df["mood"].str.strip().str.lower()
        df["genre"]    = df["genre"].str.strip().str.lower()
        return df
    except FileNotFoundError:
        print(f"Warning: songs.csv not found at {DATA_PATH}")
        return pd.DataFrame(columns=["song_name","artist","language","mood","genre","year"])


def get_songs_by_mood(mood: str, language: str = None, n: int = 5) -> pd.DataFrame:
    """
    Returns songs filtered by mood and optionally by language.

    Args:
        mood     : e.g. 'happy', 'sad', 'romantic'
        language : e.g. 'bollywood', 'hollywood', 'bengali'
        n        : number of songs to return

    Returns:
        A DataFrame of matching songs.
    """
    df = load_songs()
    mood_lower = mood.lower()

    # Fuzzy mood match (handles partial matches)
    result = df[df["mood"].str.contains(mood_lower, na=False)]

    if language:
        lang_lower = language.lower()
        result = result[result["language"].str.contains(lang_lower, na=False)]

    return result.sample(min(n, len(result))) if len(result) > 0 else result


def get_all_moods() -> list:
    """Returns a sorted list of unique moods in the dataset."""
    df = load_songs()
    return sorted(df["mood"].dropna().unique().tolist())


def get_dataset_stats() -> dict:
    """Returns basic statistics about the songs dataset."""
    df = load_songs()
    return {
        "total":      len(df),
        "bollywood":  len(df[df["language"] == "bollywood"]),
        "hollywood":  len(df[df["language"] == "hollywood"]),
        "bengali":    len(df[df["language"] == "bengali"]),
        "moods":      df["mood"].nunique(),
        "genres":     df["genre"].nunique(),
    }


def search_songs(query: str) -> pd.DataFrame:
    """
    Searches songs by name or artist (case-insensitive).

    Args:
        query : search term

    Returns:
        Matching rows from the DataFrame.
    """
    df = load_songs()
    q  = query.lower()
    mask = (
        df["song_name"].str.lower().str.contains(q, na=False) |
        df["artist"].str.lower().str.contains(q, na=False)
    )
    return df[mask]
