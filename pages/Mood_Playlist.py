"""
pages/Mood_Playlist.py
Feature 2: User selects a mood → AI generates curated playlists across 3 languages.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.gemini_helper import call_gemini, mood_playlist_prompt
from utils.recommendation_engine import get_songs_by_mood, get_dataset_stats

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(page_title="Mood Playlist · MuseMatch AI", page_icon="🎭", layout="wide")

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.page-header {
    background: linear-gradient(135deg, #0f3460 0%, #1a1a2e 100%);
    border-radius: 16px; padding: 30px 36px; margin-bottom: 28px;
    border-left: 5px solid #f5a623;
}
.page-header h1 { color: #f5a623; margin: 0; font-size: 2rem; }
.page-header p  { color: #a8b2d8; margin: 6px 0 0; }

.mood-btn {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 2px solid #2d3f6b; border-radius: 12px;
    padding: 18px 10px; text-align: center; cursor: pointer;
    transition: all 0.2s; width: 100%;
}

.meta-card {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b; border-radius: 12px;
    padding: 20px; text-align: center;
}
.meta-label { color: #8892b0; font-size: 0.78rem; text-transform: uppercase; letter-spacing: 1px; }
.meta-value { color: #f5a623; font-weight: 700; font-size: 1.1rem; margin-top: 6px; }

.playlist-item {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b; border-radius: 10px;
    padding: 14px 18px; margin-bottom: 10px;
    display: flex; align-items: center; gap: 12px;
}
.track-num { color: #8892b0; font-size: 0.85rem; min-width: 24px; }
.track-info { flex: 1; }
.track-name   { color: #ccd6f6; font-weight: 600; }
.track-artist { color: #8892b0; font-size: 0.83rem; }
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎵 MuseMatch AI")
    st.markdown("---")
    st.page_link("app.py",                     label="🏠 Home")
    st.page_link("pages/Situation_Analyzer.py", label="🧠 Situation Analyzer")
    st.page_link("pages/Mood_Playlist.py",      label="🎭 Mood Playlist")
    st.page_link("pages/Lyric_Generator.py",    label="✍️ Lyric Generator")
    st.page_link("pages/About.py",              label="ℹ️ About")
    st.markdown("---")
    stats = get_dataset_stats()
    st.metric("Total Songs", stats["total"])
    st.metric("Languages", "3")

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>🎭 Mood Playlist Generator</h1>
    <p>Select your current mood. Get an AI-curated playlist across Bollywood, Hollywood & Bengali music.</p>
</div>
""", unsafe_allow_html=True)

# ─── Mood Grid ───────────────────────────────────────────────────────────────
MOODS = {
    "😊 Happy":           ("happy",          "#4caf50"),
    "😢 Sad":             ("sad",            "#5c6bc0"),
    "💕 Romantic":        ("romantic",       "#e91e63"),
    "💔 Heartbroken":     ("heartbroken",    "#9c27b0"),
    "🚀 Motivated":       ("motivational",   "#ff9800"),
    "😌 Chill":           ("chill",          "#00bcd4"),
    "🌅 Nostalgic":       ("nostalgic",      "#ff7043"),
    "📚 Exam Stress":     ("exam stress",    "#607d8b"),
    "🥺 Missing Someone": ("missing someone","#ec407a"),
}

st.markdown("### 🎯 Select Your Mood")
cols = st.columns(3)
selected_mood_key   = st.session_state.get("selected_mood", None)
selected_mood_value = st.session_state.get("selected_mood_value", None)

for i, (label, (value, color)) in enumerate(MOODS.items()):
    with cols[i % 3]:
        border = color if selected_mood_key == label else "#2d3f6b"
        if st.button(label, key=f"mood_{i}", use_container_width=True):
            st.session_state["selected_mood"]       = label
            st.session_state["selected_mood_value"] = value
            selected_mood_key   = label
            selected_mood_value = value

# ─── Generate Playlist ────────────────────────────────────────────────────────
if selected_mood_key:
    st.markdown(f"---\n### 🎵 Playlist for **{selected_mood_key}**")

    gen_btn = st.button("✨ Generate AI Playlist", type="primary", use_container_width=True)

    if gen_btn:
        with st.spinner(f"🎵 Curating the perfect {selected_mood_key} playlist..."):
            prompt   = mood_playlist_prompt(selected_mood_value)
            response = call_gemini(prompt, temperature=0.6)

        if response.startswith("⚠️"):
            st.error(response)
        else:
            lines = [l.strip() for l in response.split("\n") if l.strip()]

            # Parse metadata
            energy  = next((l.replace("ENERGY LEVEL:", "").strip() for l in lines if l.startswith("ENERGY LEVEL:")), "–")
            tone    = next((l.replace("EMOTIONAL TONE:", "").strip() for l in lines if l.startswith("EMOTIONAL TONE:")), "–")
            context = next((l.replace("LISTENING CONTEXT:", "").strip() for l in lines if l.startswith("LISTENING CONTEXT:")), "–")

            # Metadata cards
            m1, m2, m3 = st.columns(3)
            with m1:
                st.markdown(f"""<div class="meta-card">
                    <div class="meta-label">⚡ Energy Level</div>
                    <div class="meta-value">{energy}</div></div>""", unsafe_allow_html=True)
            with m2:
                st.markdown(f"""<div class="meta-card">
                    <div class="meta-label">🎶 Emotional Tone</div>
                    <div class="meta-value" style="font-size:0.88rem">{tone[:60]}</div></div>""", unsafe_allow_html=True)
            with m3:
                st.markdown(f"""<div class="meta-card">
                    <div class="meta-label">🕐 Best For</div>
                    <div class="meta-value" style="font-size:0.88rem">{context[:60]}</div></div>""", unsafe_allow_html=True)

            st.markdown("")

            # Parse song sections
            raw = response
            boll_s  = raw.find("BOLLYWOOD PLAYLIST:")
            holly_s = raw.find("HOLLYWOOD PLAYLIST:")
            beng_s  = raw.find("BENGALI PLAYLIST:")

            def parse_playlist(text: str) -> list:
                songs = []
                for line in text.split("\n"):
                    line = line.strip()
                    if line and line[0].isdigit() and "." in line[:3]:
                        content = line.split(".", 1)[1].strip()
                        parts   = content.split(" - ", 1)
                        name    = parts[0].strip()
                        artist  = parts[1].strip() if len(parts) > 1 else ""
                        songs.append((name, artist))
                return songs

            boll_text  = raw[boll_s:holly_s] if boll_s != -1 and holly_s != -1 else ""
            holly_text = raw[holly_s:beng_s] if holly_s != -1 and beng_s != -1 else ""
            beng_text  = raw[beng_s:]        if beng_s != -1 else ""

            def render_playlist(songs: list, flag: str):
                if not songs:
                    st.info("No songs parsed. Check the full AI response below.")
                    return
                for idx, (name, artist) in enumerate(songs, 1):
                    st.markdown(f"""
                    <div class="playlist-item">
                        <div class="track-num">{idx}</div>
                        <div class="track-info">
                            <div class="track-name">{flag} {name}</div>
                            <div class="track-artist">👤 {artist}</div>
                        </div>
                        <div style="color:#8892b0;font-size:1.2rem">▶</div>
                    </div>""", unsafe_allow_html=True)

            tab1, tab2, tab3 = st.tabs(["🎬 Bollywood", "🌍 Hollywood", "🐟 Bengali"])
            with tab1: render_playlist(parse_playlist(boll_text),  "🎬")
            with tab2: render_playlist(parse_playlist(holly_text), "🌍")
            with tab3: render_playlist(parse_playlist(beng_text),  "🐟")

            with st.expander("📄 Full AI Response"):
                st.text(response)

            st.success("🎧 Your playlist is ready! Tap play and enjoy the vibe.")

# ─── Dataset Preview ─────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### 📊 From our Song Database")
import pandas as pd
df = pd.read_csv(os.path.join(os.path.dirname(__file__), "..", "data", "songs.csv"))
mood_filter = st.selectbox("Filter by mood:", ["All"] + sorted(df["mood"].unique().tolist()))
lang_filter = st.selectbox("Filter by language:", ["All"] + sorted(df["language"].unique().tolist()))

filtered = df.copy()
if mood_filter != "All": filtered = filtered[filtered["mood"] == mood_filter]
if lang_filter != "All": filtered = filtered[filtered["language"] == lang_filter]

st.dataframe(
    filtered[["song_name","artist","language","mood","genre","year"]].reset_index(drop=True),
    use_container_width=True, height=300
)
