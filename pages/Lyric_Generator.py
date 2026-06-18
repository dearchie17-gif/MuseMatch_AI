"""
pages/Lyric_Generator.py
Feature 3: AI generates original song lyrics inspired by a reference song + theme.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.gemini_helper import call_gemini, lyric_generator_prompt

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(page_title="Lyric Generator · MuseMatch AI", page_icon="✍️", layout="wide")

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.page-header {
    background: linear-gradient(135deg, #1a0533 0%, #2d1b69 100%);
    border-radius: 16px; padding: 30px 36px; margin-bottom: 28px;
    border-left: 5px solid #a855f7;
}
.page-header h1 { color: #a855f7; margin: 0; font-size: 2rem; }
.page-header p  { color: #c4b5fd; margin: 6px 0 0; }

.lyric-box {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b; border-radius: 16px;
    padding: 32px 36px; margin: 20px 0;
    font-family: 'Georgia', serif; line-height: 2;
}
.lyric-section-title {
    color: #a855f7; font-weight: 700; font-size: 0.85rem;
    text-transform: uppercase; letter-spacing: 2px;
    border-bottom: 1px solid #2d3f6b; padding-bottom: 8px;
    margin: 24px 0 12px;
}
.lyric-line { color: #ccd6f6; font-size: 1.05rem; }
.chorus-line { color: #f5a623; font-size: 1.1rem; font-style: italic; }
.bridge-line { color: #64ffda; font-size: 1rem; font-style: italic; }

.tag-pill {
    display: inline-block; border-radius: 50px; padding: 5px 16px;
    margin: 4px; font-size: 0.85rem; font-weight: 600;
}
.tag-mood  { background: rgba(168,85,247,0.2); border: 1px solid rgba(168,85,247,0.4); color: #a855f7; }
.tag-tempo { background: rgba(245,166,35,0.2);  border: 1px solid rgba(245,166,35,0.4);  color: #f5a623; }
.tag-instr { background: rgba(100,255,218,0.1); border: 1px solid rgba(100,255,218,0.3); color: #64ffda; }

.reference-card {
    background: linear-gradient(145deg,#2d1b69,#1a0533);
    border: 1px solid #4c1d95; border-radius: 10px;
    padding: 14px 18px; margin-bottom: 8px; cursor: pointer;
}
.reference-card:hover { border-color: #a855f7; }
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
    st.info("💡 All lyrics are **100% original** — never copied!")

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>✍️ AI Lyric Generator</h1>
    <p>Give the AI a song for emotional inspiration + your theme. Watch original, heartfelt lyrics emerge.</p>
</div>
""", unsafe_allow_html=True)

# ─── Quick Reference Suggestions ─────────────────────────────────────────────
REFERENCE_EXAMPLES = [
    ("Kesariya", "Bollywood · Romantic · Dreamy"),
    ("Tum Hi Ho", "Bollywood · Emotional · Soulful"),
    ("Channa Mereya", "Bollywood · Heartbreak · Deep"),
    ("Fix You", "Hollywood · Comfort · Healing"),
    ("Perfect", "Hollywood · Romantic · Warm"),
    ("Ekla Cholo Re", "Bengali · Motivational · Brave"),
]
THEME_EXAMPLES = [
    "College life and friendships",
    "Exam pressure and self-doubt",
    "Falling in love for the first time",
    "Missing home and family",
    "Achieving a dream after failure",
    "Long-distance relationship",
]

col_ref, col_theme = st.columns(2)

with col_ref:
    st.markdown("**🎵 Song Reference** *(emotional style to match)*")
    st.caption("Quick picks:")
    selected_ref = None
    for ref, desc in REFERENCE_EXAMPLES:
        if st.button(f"♪ {ref}", key=f"ref_{ref}", help=desc):
            selected_ref = ref

with col_theme:
    st.markdown("**💡 Theme** *(what should the lyrics be about)*")
    st.caption("Quick picks:")
    selected_theme = None
    for th in THEME_EXAMPLES:
        if st.button(f"📌 {th[:35]}", key=f"th_{th}"):
            selected_theme = th

st.markdown("---")

# ─── Input Fields ─────────────────────────────────────────────────────────────
i_col1, i_col2 = st.columns(2)
with i_col1:
    song_ref = st.text_input(
        "🎵 Song Reference:",
        value=selected_ref or "",
        placeholder="e.g. Kesariya, Fix You, Perfect...",
    )
with i_col2:
    theme = st.text_input(
        "💡 Theme for lyrics:",
        value=selected_theme or "",
        placeholder="e.g. College life, Missing hometown, First love...",
    )

# Language style
lang_style = st.radio(
    "Language style:",
    ["Hinglish (Hindi + English)", "Pure Hindi", "Pure English", "Bengali + English"],
    horizontal=True,
)

# ─── Generate Button ─────────────────────────────────────────────────────────
gen_btn = st.button("🎼 Generate Original Lyrics", type="primary", use_container_width=True)

# ─── Generation ──────────────────────────────────────────────────────────────
if gen_btn:
    if not song_ref.strip():
        st.warning("Please enter a song reference for emotional inspiration!")
    elif not theme.strip():
        st.warning("Please enter a theme for the lyrics!")
    else:
        with st.spinner("✍️ The AI muse is composing original lyrics just for you..."):
            # Add language preference to prompt
            extended_prompt = lyric_generator_prompt(song_ref.strip(), theme.strip())
            extended_prompt += f"\n\nWrite the lyrics in {lang_style} style."
            response = call_gemini(extended_prompt, temperature=0.9, max_tokens=1500)

        if response.startswith("⚠️"):
            st.error(response)
        else:
            st.markdown("---")
            st.markdown(f"### 🎵 Original Lyrics — *Inspired by {song_ref} · Theme: {theme}*")

            # ── Parse sections ──────────────────────────────────────────────
            sections = {
                "VERSE 1": [],
                "CHORUS":  [],
                "VERSE 2": [],
                "BRIDGE":  [],
            }
            current_section = None
            meta_mood  = ""
            meta_tempo = ""
            meta_instr = ""

            for line in response.split("\n"):
                stripped = line.strip()
                if not stripped:
                    continue
                upper = stripped.upper()
                if "[VERSE 1]" in upper or "VERSE 1" == upper:
                    current_section = "VERSE 1"
                elif "[CHORUS]" in upper or "CHORUS" == upper:
                    current_section = "CHORUS"
                elif "[VERSE 2]" in upper or "VERSE 2" == upper:
                    current_section = "VERSE 2"
                elif "[BRIDGE]" in upper or "BRIDGE" == upper:
                    current_section = "BRIDGE"
                elif stripped.startswith("MOOD:"):
                    meta_mood = stripped.replace("MOOD:", "").strip()
                elif stripped.startswith("TEMPO:"):
                    meta_tempo = stripped.replace("TEMPO:", "").strip()
                elif stripped.startswith("INSTRUMENTS:"):
                    meta_instr = stripped.replace("INSTRUMENTS:", "").strip()
                elif current_section:
                    # Don't add section label lines themselves
                    if stripped not in ["[VERSE 1]","[CHORUS]","[VERSE 2]","[BRIDGE]",
                                        "VERSE 1","CHORUS","VERSE 2","BRIDGE"]:
                        sections[current_section].append(stripped)

            # ── Render lyrics card ──────────────────────────────────────────
            lyric_html = '<div class="lyric-box">'

            section_styles = {
                "VERSE 1": "lyric-line",
                "CHORUS":  "chorus-line",
                "VERSE 2": "lyric-line",
                "BRIDGE":  "bridge-line",
            }
            section_icons = {
                "VERSE 1": "📜",
                "CHORUS":  "🎶",
                "VERSE 2": "📜",
                "BRIDGE":  "🌉",
            }

            for section, lines in sections.items():
                if lines:
                    lyric_html += f'<div class="lyric-section-title">{section_icons[section]} {section}</div>'
                    for ln in lines:
                        lyric_html += f'<div class="{section_styles[section]}">{ln}</div>'

            lyric_html += "</div>"
            st.markdown(lyric_html, unsafe_allow_html=True)

            # ── Metadata tags ───────────────────────────────────────────────
            if meta_mood or meta_tempo or meta_instr:
                st.markdown("**🎛️ Song Metadata:**")
                tags_html = ""
                if meta_mood:  tags_html += f'<span class="tag-pill tag-mood">🎭 {meta_mood}</span>'
                if meta_tempo: tags_html += f'<span class="tag-pill tag-tempo">⚡ {meta_tempo}</span>'
                if meta_instr: tags_html += f'<span class="tag-pill tag-instr">🎸 {meta_instr}</span>'
                st.markdown(tags_html, unsafe_allow_html=True)

            st.markdown("")

            # ── Copy text ───────────────────────────────────────────────────
            st.markdown("**📋 Copy your lyrics:**")
            all_lyrics = ""
            for section, lines in sections.items():
                if lines:
                    all_lyrics += f"\n[{section}]\n" + "\n".join(lines) + "\n"
            st.text_area("", value=all_lyrics.strip(), height=200, key="copy_lyrics")

            with st.expander("📄 Full AI Response"):
                st.text(response)

            st.success("🎵 Your original lyrics are ready! Save them before refreshing.")
