"""
MuseMatch AI - app.py
Main entry point for the Streamlit application.
This file sets up the navigation and homepage.
"""

import streamlit as st

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MuseMatch AI 🎵",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ─────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Global font and background */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* Gradient hero banner */
.hero-banner {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 40%, #0f3460 100%);
    border-radius: 20px;
    padding: 50px 40px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.4);
}

.hero-title {
    font-size: 3.2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #e94560, #f5a623, #e94560);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0;
}

.hero-sub {
    color: #a8b2d8;
    font-size: 1.2rem;
    margin-top: 12px;
}

/* Feature cards */
.feature-card {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b;
    border-radius: 16px;
    padding: 28px 24px;
    text-align: center;
    transition: transform 0.2s, box-shadow 0.2s;
    height: 100%;
}

.feature-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 12px 28px rgba(233,69,96,0.2);
}

.feature-icon { font-size: 2.5rem; margin-bottom: 14px; }
.feature-title { color: #e94560; font-weight: 600; font-size: 1.1rem; margin-bottom: 8px; }
.feature-desc  { color: #8892b0; font-size: 0.9rem; line-height: 1.5; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b35 0%, #1a1a2e 100%);
}

/* Stat badges */
.stat-row { display: flex; gap: 16px; justify-content: center; margin-top: 30px; flex-wrap: wrap; }
.stat-badge {
    background: rgba(233,69,96,0.15);
    border: 1px solid rgba(233,69,96,0.3);
    border-radius: 50px;
    padding: 8px 22px;
    color: #e94560;
    font-weight: 600;
    font-size: 0.9rem;
}
</style>
""", unsafe_allow_html=True)

# ─── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎵 MuseMatch AI")
    st.markdown("---")
    st.markdown("""
    **Navigate:**
    - 🏠 Home ← *you are here*
    - 🧠 [Situation Analyzer](Situation_Analyzer)
    - 🎭 [Mood Playlist](Mood_Playlist)
    - ✍️ [Lyric Generator](Lyric_Generator)
    - ℹ️ [About](About)
    """)
    st.markdown("---")
    st.markdown("<small style='color:#8892b0'>Powered by Gemini AI</small>", unsafe_allow_html=True)

# ─── Hero Banner ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
    <p class="hero-title">🎵 MuseMatch AI</p>
    <p class="hero-sub">
        Your context-aware AI music companion.<br>
        Tell me how you feel — I'll find the perfect song.
    </p>
    <div class="stat-row">
        <span class="stat-badge">90+ Songs Dataset</span>
        <span class="stat-badge">Bollywood · Hollywood · Bengali</span>
        <span class="stat-badge">Gemini AI Powered</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ─── Feature Cards ────────────────────────────────────────────────────────────
st.markdown("### ✨ What can MuseMatch AI do for you?")
st.markdown("")

col1, col2, col3, col4 = st.columns(4)

cards = [
    ("🧠", "Situation Analyzer",
     "Describe your life moment. AI detects your emotions and recommends songs across 3 languages.",
     "pages/Situation_Analyzer.py"),
    ("🎭", "Mood Playlist",
     "Choose a mood from 9 options. Get curated Bollywood, Hollywood & Bengali playlists instantly.",
     "pages/Mood_Playlist.py"),
    ("✍️", "Lyric Generator",
     "Pick a song style + theme. AI crafts original, never-seen-before lyrics just for you.",
     "pages/Lyric_Generator.py"),
    ("ℹ️", "About Project",
     "Learn what's under the hood — APIs, datasets, architecture, and the team behind it.",
     "pages/About.py"),
]

for col, (icon, title, desc, _) in zip([col1, col2, col3, col4], cards):
    with col:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

# ─── How It Works ────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### 🔄 How It Works")

step1, step2, step3 = st.columns(3)
with step1:
    st.info("**Step 1: You Express** 💬\nType your situation or pick a mood")
with step2:
    st.info("**Step 2: AI Analyzes** 🧠\nGemini detects emotions & context")
with step3:
    st.info("**Step 3: Songs Arrive** 🎵\nPersonalized recommendations in seconds")

# ─── Footer ──────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown(
    "<center><small style='color:#8892b0'>MuseMatch AI · Built with ❤️ using Streamlit + Gemini API · "
    "Portfolio Project</small></center>",
    unsafe_allow_html=True
)
