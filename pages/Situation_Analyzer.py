"""
pages/Situation_Analyzer.py
Feature 1: Users describe a life situation → AI detects emotions → recommends songs.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.gemini_helper import call_gemini, situation_analysis_prompt

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(page_title="Situation Analyzer · MuseMatch AI", page_icon="🧠", layout="wide")

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.page-header {
    background: linear-gradient(135deg, #0f3460 0%, #16213e 100%);
    border-radius: 16px; padding: 30px 36px; margin-bottom: 28px;
    border-left: 5px solid #e94560;
}
.page-header h1 { color: #e94560; margin: 0; font-size: 2rem; }
.page-header p  { color: #a8b2d8; margin: 6px 0 0; }

.emotion-badge {
    display: inline-block;
    background: rgba(233,69,96,0.15);
    border: 1px solid rgba(233,69,96,0.4);
    color: #e94560; border-radius: 50px;
    padding: 6px 18px; font-weight: 600; margin: 4px;
}

.section-header {
    background: linear-gradient(90deg, #1e2a45, #0d1b35);
    border-radius: 10px; padding: 12px 20px; margin: 20px 0 10px;
    border-left: 4px solid #e94560;
    color: #ccd6f6; font-weight: 600; font-size: 1.05rem;
}

.song-card {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b; border-radius: 12px;
    padding: 18px 20px; margin-bottom: 12px;
    transition: border-color 0.2s;
}
.song-card:hover { border-color: #e94560; }
.song-title  { color: #ccd6f6; font-weight: 600; font-size: 1rem; }
.song-artist { color: #8892b0; font-size: 0.85rem; margin: 2px 0; }
.song-why    { color: #a8b2d8; font-size: 0.88rem; margin-top: 8px; line-height: 1.5; }

.context-box {
    background: rgba(233,69,96,0.07);
    border: 1px solid rgba(233,69,96,0.2);
    border-radius: 10px; padding: 16px 20px; margin: 16px 0;
    color: #ccd6f6; font-size: 0.95rem; line-height: 1.6;
}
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
    st.markdown("<small style='color:#8892b0'>Powered by Gemini AI</small>", unsafe_allow_html=True)

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
    <h1>🧠 Situation Analyzer</h1>
    <p>Describe what's happening in your life. The AI will understand your emotions and find songs that truly get you.</p>
</div>
""", unsafe_allow_html=True)

# ─── Example Situations ───────────────────────────────────────────────────────
st.markdown("**💡 Try one of these situations, or write your own:**")
examples = [
    "I got less marks in my exam and feel like I've disappointed everyone.",
    "I am slowly falling in love with my best friend.",
    "I miss my hometown and my family so much right now.",
    "I had a big fight with my best friend and I don't know if we'll be okay.",
    "I just achieved my goal after years of hard work!",
    "I'm feeling lost and don't know what to do with my life.",
]

cols = st.columns(3)
selected_example = None
for i, ex in enumerate(examples):
    with cols[i % 3]:
        if st.button(f"💬 {ex[:45]}...", key=f"ex_{i}", use_container_width=True):
            selected_example = ex

# ─── Input Area ───────────────────────────────────────────────────────────────
st.markdown("---")
default_text = selected_example if selected_example else ""
situation = st.text_area(
    "✍️ Describe your situation:",
    value=default_text,
    height=120,
    placeholder="Example: I finally cleared my semester exams after struggling all year. I feel relieved and proud but also exhausted.",
    max_chars=500,
)

char_count = len(situation)
st.caption(f"{char_count}/500 characters")

# ─── Analyze Button ───────────────────────────────────────────────────────────
analyze_btn = st.button("🔍 Analyze & Find Songs", type="primary", use_container_width=True)

# ─── Processing ───────────────────────────────────────────────────────────────
if analyze_btn:
    if not situation.strip():
        st.warning("Please describe your situation first! 😊")
    elif len(situation.strip()) < 10:
        st.warning("Please write a bit more so the AI can understand your situation better.")
    else:
        with st.spinner("🎵 MuseMatch AI is reading your situation and finding the perfect songs..."):
            prompt   = situation_analysis_prompt(situation)
            response = call_gemini(prompt, temperature=0.7)

        if response.startswith("⚠️"):
            st.error(response)
            st.info("💡 Make sure your GEMINI_API_KEY is set correctly in the .env file.")
        else:
            # ── Parse the response ──────────────────────────────────────────
            lines = [l.strip() for l in response.split("\n") if l.strip()]

            # Extract emotion badges
            primary   = next((l.replace("PRIMARY EMOTION:", "").strip() for l in lines if l.startswith("PRIMARY EMOTION:")), "")
            secondary = next((l.replace("SECONDARY EMOTION:", "").strip() for l in lines if l.startswith("SECONDARY EMOTION:")), "")
            context   = next((l.replace("CONTEXT:", "").strip() for l in lines if l.startswith("CONTEXT:")), "")

            # ── Emotion Display ─────────────────────────────────────────────
            st.markdown("---")
            st.markdown("### 🎯 Emotional Analysis")

            em_col1, em_col2, em_col3 = st.columns(3)
            with em_col1:
                st.markdown(f"""
                <div style="text-align:center; background:linear-gradient(145deg,#1e2a45,#0d1b35);
                     border:1px solid #2d3f6b; border-radius:12px; padding:20px;">
                    <div style="font-size:2rem">😔</div>
                    <div style="color:#8892b0; font-size:0.8rem; margin-top:4px">PRIMARY EMOTION</div>
                    <div style="color:#e94560; font-weight:700; font-size:1.2rem; margin-top:6px">{primary}</div>
                </div>""", unsafe_allow_html=True)

            with em_col2:
                st.markdown(f"""
                <div style="text-align:center; background:linear-gradient(145deg,#1e2a45,#0d1b35);
                     border:1px solid #2d3f6b; border-radius:12px; padding:20px;">
                    <div style="font-size:2rem">💭</div>
                    <div style="color:#8892b0; font-size:0.8rem; margin-top:4px">SECONDARY EMOTION</div>
                    <div style="color:#f5a623; font-weight:700; font-size:1.2rem; margin-top:6px">{secondary}</div>
                </div>""", unsafe_allow_html=True)

            with em_col3:
                st.markdown(f"""
                <div style="text-align:center; background:linear-gradient(145deg,#1e2a45,#0d1b35);
                     border:1px solid #2d3f6b; border-radius:12px; padding:20px;">
                    <div style="font-size:2rem">🎵</div>
                    <div style="color:#8892b0; font-size:0.8rem; margin-top:4px">AI CONTEXT</div>
                    <div style="color:#64ffda; font-weight:600; font-size:0.85rem; margin-top:6px">{context[:80]}...</div>
                </div>""", unsafe_allow_html=True)

            st.markdown("")

            # ── Song Sections ───────────────────────────────────────────────
            def render_song_section(title: str, flag: str, section_text: str):
                st.markdown(f'<div class="section-header">{flag} {title}</div>', unsafe_allow_html=True)
                # Parse numbered songs from raw text
                song_lines = [l for l in section_text.split("\n") if l.strip()]
                i = 0
                while i < len(song_lines):
                    line = song_lines[i].strip()
                    if line and line[0].isdigit() and "." in line[:3]:
                        song_info = line.split(".", 1)[1].strip() if "." in line else line
                        why = ""
                        if i + 1 < len(song_lines) and song_lines[i+1].strip().startswith("WHY:"):
                            why = song_lines[i+1].strip().replace("WHY:", "").strip()
                            i += 1
                        # Split name and artist
                        parts = song_info.split(" - ", 1)
                        name   = parts[0].strip() if parts else song_info
                        artist = parts[1].strip() if len(parts) > 1 else ""
                        st.markdown(f"""
                        <div class="song-card">
                            <div class="song-title">🎵 {name}</div>
                            <div class="song-artist">👤 {artist}</div>
                            {"<div class='song-why'>💬 " + why + "</div>" if why else ""}
                        </div>""", unsafe_allow_html=True)
                    i += 1

            # Split raw response into sections
            raw = response
            boll_start  = raw.find("BOLLYWOOD SONGS:")
            holly_start = raw.find("HOLLYWOOD SONGS:")
            beng_start  = raw.find("BENGALI SONGS:")

            boll_text  = raw[boll_start:holly_start]  if boll_start != -1 and holly_start != -1 else ""
            holly_text = raw[holly_start:beng_start]  if holly_start != -1 and beng_start != -1 else ""
            beng_text  = raw[beng_start:]             if beng_start != -1 else ""

            tab1, tab2, tab3 = st.tabs(["🎬 Bollywood", "🌍 Hollywood", "🐟 Bengali"])
            with tab1: render_song_section("Bollywood Picks", "🎬", boll_text)
            with tab2: render_song_section("Hollywood Picks", "🌍", holly_text)
            with tab3: render_song_section("Bengali Picks",   "🐟", beng_text)

            # ── Full AI Response (expandable) ───────────────────────────────
            with st.expander("📄 View Full AI Response"):
                st.text(response)

            st.success("🎵 Song recommendations ready! Start listening and let the music heal you.")
