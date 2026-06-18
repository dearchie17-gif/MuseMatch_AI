"""
pages/About.py
About page: project info, learning notes, architecture, and viva questions.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from utils.recommendation_engine import get_dataset_stats

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(page_title="About · MuseMatch AI", page_icon="ℹ️", layout="wide")

# ─── CSS ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.about-header {
    background: linear-gradient(135deg, #0a2342 0%, #1a1a2e 100%);
    border-radius: 16px; padding: 30px 36px; margin-bottom: 28px;
    border-left: 5px solid #64ffda;
}
.about-header h1 { color: #64ffda; margin: 0; font-size: 2rem; }
.about-header p  { color: #a8b2d8; margin: 6px 0 0; }

.learn-card {
    background: linear-gradient(145deg, #1e2a45, #0d1b35);
    border: 1px solid #2d3f6b; border-radius: 14px;
    padding: 22px 24px; margin-bottom: 14px;
}
.learn-title { color: #64ffda; font-weight: 700; font-size: 1rem; margin-bottom: 8px; }
.learn-body  { color: #a8b2d8; font-size: 0.92rem; line-height: 1.7; }

.viva-q { color: #e94560; font-weight: 600; margin-top: 16px; }
.viva-a { color: #a8b2d8; font-size: 0.9rem; line-height: 1.6; margin-top: 4px; }

.arch-box {
    background: #0d1b35; border: 1px solid #2d3f6b;
    border-radius: 12px; padding: 20px; font-family: monospace;
    color: #64ffda; font-size: 0.85rem; line-height: 1.8;
    white-space: pre;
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

# ─── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="about-header">
    <h1>ℹ️ About MuseMatch AI</h1>
    <p>Project details, architecture, learning notes, and 20 viva Q&amp;A for your exam.</p>
</div>
""", unsafe_allow_html=True)

# ─── Stats Row ────────────────────────────────────────────────────────────────
stats = get_dataset_stats()
s1, s2, s3, s4, s5 = st.columns(5)
s1.metric("🎵 Total Songs", stats["total"])
s2.metric("🎬 Bollywood",   stats["bollywood"])
s3.metric("🌍 Hollywood",   stats["hollywood"])
s4.metric("🐟 Bengali",     stats["bengali"])
s5.metric("🎭 Moods",       stats["moods"])

st.markdown("---")

# ─── Tabs ────────────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📋 Abstract", "🏗️ Architecture", "📚 Learning Notes", "❓ Viva Q&A", "🔮 Future Scope"
])

# ── Tab 1: Abstract ──────────────────────────────────────────────────────────
with tab1:
    st.markdown("### 📋 Project Abstract")
    st.info("""
MuseMatch AI is a context-aware music recommendation system powered by Google's Gemini large language model (LLM) and built with Python and Streamlit. Unlike traditional recommendation systems that rely on collaborative filtering or listening history, MuseMatch AI takes a deeply human-centric approach: it understands the *situation* or *mood* a user is experiencing and maps that to emotionally resonant music across three cultural contexts — Bollywood, Hollywood, and Bengali.

The system features three core capabilities: (1) Situation Analysis, where natural language descriptions of life events are analyzed for emotional content; (2) Mood-Based Playlist Generation with metadata like energy level and listening context; and (3) AI-powered original lyric generation inspired by reference songs. The project demonstrates the practical application of LLMs, prompt engineering, and modern web frameworks in building emotionally intelligent applications.
    """)

    st.markdown("### 🎯 Problem Statement")
    st.warning("""
Existing music apps recommend songs based on listening history, clicks, or genre tags — not on how the user *actually feels* right now. A student who just failed an exam, or someone missing home, or someone falling in love needs music that understands their emotional state at that exact moment. No current mainstream app provides this level of emotional granularity across multiple languages and cultural contexts simultaneously.
    """)

    st.markdown("### 🏆 Objectives")
    objectives = [
        "Analyze natural language situation descriptions to detect primary and secondary emotions.",
        "Recommend emotionally appropriate songs across Bollywood, Hollywood, and Bengali music.",
        "Generate curated playlists based on 9 distinct moods with contextual metadata.",
        "Create 100% original song lyrics inspired by the emotional style of reference songs.",
        "Demonstrate real-world Gemini API integration with secure key handling.",
        "Build a portfolio-quality web application using modern Python tools.",
    ]
    for i, obj in enumerate(objectives, 1):
        st.markdown(f"**{i}.** {obj}")

    st.markdown("### 🔬 Methodology")
    st.success("""
**Step 1 — User Input:** The user either describes a life situation in natural language or selects from 9 mood options.

**Step 2 — Prompt Engineering:** A carefully designed prompt template structures the user input and instructs Gemini to perform emotion detection + music recommendation in a specific parseable format.

**Step 3 — Gemini API Call:** The structured prompt is sent to Google's Gemini 1.5 Flash model, which returns emotionally-aware recommendations.

**Step 4 — Response Parsing:** The app parses the structured AI response and renders it using custom-styled Streamlit components.

**Step 5 — Dataset Supplement:** A curated songs.csv dataset (90+ songs) provides additional filtering and browsing capability.
    """)

    st.markdown("### 🏁 Conclusion")
    st.markdown("""
MuseMatch AI demonstrates that LLMs can go far beyond text generation — they can act as emotionally intelligent recommendation agents. By combining prompt engineering with a clean Streamlit UI and a curated dataset, this project delivers a genuinely useful tool that bridges technology and human emotion. It serves as a strong portfolio project showcasing API integration, UI design, data handling, and AI application development.
    """)

# ── Tab 2: Architecture ──────────────────────────────────────────────────────
with tab2:
    st.markdown("### 🏗️ Project Architecture")
    st.markdown("""
    <div class="arch-box">
MuseMatch_AI/
│
├── app.py                    ← Main Streamlit app (homepage + navigation)
│
├── pages/
│   ├── Situation_Analyzer.py ← Feature 1: Emotion detection + song reco
│   ├── Mood_Playlist.py      ← Feature 2: Mood-based playlist generation
│   ├── Lyric_Generator.py    ← Feature 3: Original lyric generation
│   └── About.py              ← Project info, learning notes, viva Q&A
│
├── data/
│   └── songs.csv             ← 90+ real songs (Bollywood/Hollywood/Bengali)
│
├── utils/
│   ├── __init__.py           ← Makes utils a Python package
│   ├── gemini_helper.py      ← Gemini API calls + prompt templates
│   └── recommendation_engine.py ← CSV-based filtering & search
│
├── .env                      ← API key (NOT committed to GitHub)
├── requirements.txt          ← Python dependencies
└── README.md                 ← Setup & usage guide
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🔄 Data Flow")
    st.markdown("""
    ```
    User Input
        ↓
    Streamlit Page (pages/*.py)
        ↓
    Prompt Template (utils/gemini_helper.py)
        ↓
    Gemini API (Google AI)
        ↓
    Response Parser
        ↓
    Custom UI Components
        ↓
    User sees recommendations
    ```
    """)

    st.markdown("### 🛠️ Tech Stack")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
| Component | Technology |
|-----------|-----------|
| Frontend  | Streamlit |
| AI Engine | Google Gemini 1.5 Flash |
| Language  | Python 3.10+ |
| Data      | Pandas + CSV |
        """)
    with col2:
        st.markdown("""
| Component | Technology |
|-----------|-----------|
| API Library | google-generativeai |
| Env Vars  | python-dotenv |
| Deployment | Streamlit Cloud |
| Hosting   | GitHub |
        """)

# ── Tab 3: Learning Notes ────────────────────────────────────────────────────
with tab3:
    st.markdown("### 📚 Learning Notes — Understand the Tech")

    notes = [
        ("1. What is an LLM?",
         "LLM stands for Large Language Model. It's an AI trained on massive amounts of text data (books, websites, code) to understand and generate human language. Examples: GPT-4, Gemini, LLaMA. They work by predicting the next most likely word/token given context. MuseMatch uses Gemini as its LLM brain."),
        ("2. What is the Gemini API?",
         "Gemini is Google's family of LLMs. The Gemini API lets developers send text prompts to Gemini and get AI-generated responses. We use 'gemini-1.5-flash' — it's fast, capable, and has a free tier. You access it via the google-generativeai Python library by calling generate_content(prompt)."),
        ("3. What is Streamlit?",
         "Streamlit is a Python library that turns Python scripts into interactive web apps with zero HTML/CSS/JS needed. You write Python, and Streamlit renders UI components (text, buttons, charts, tabs). It's ideal for data science and AI projects. Commands like st.button(), st.text_area(), and st.tabs() create interactive UI."),
        ("4. What is Prompt Engineering?",
         "Prompt engineering is the art of writing instructions for an AI to get specific, useful outputs. A well-crafted prompt specifies: role ('You are a music therapist'), task ('Detect emotions'), format ('Format like: PRIMARY EMOTION: [word]'), and constraints ('Only recommend real songs'). MuseMatch uses carefully structured prompts to ensure consistent, parseable AI responses."),
        ("5. How does the Recommendation System work?",
         "MuseMatch combines two approaches: (a) AI Recommendations: Gemini receives the user's situation/mood + a structured prompt, and generates culturally-aware song recommendations with explanations. (b) Dataset Filtering: The songs.csv file with 90+ songs is used for filtered browsing using Pandas. The AI approach is more powerful because it understands context, not just keywords."),
        ("6. How does the Lyric Generator work?",
         "The lyric generator uses a creative prompt that asks Gemini to: (1) Take only the emotional feel of a reference song, (2) Write 100% original lyrics on a given theme, (3) Structure them as Verse 1 → Chorus → Verse 2 → Bridge. The temperature parameter is set high (0.9) for maximum creativity. The app then parses section tags like [CHORUS] from the response to display lyrics beautifully."),
        ("7. What improvements can be made?",
         "Future improvements: (1) Spotify API integration to make songs actually playable. (2) User accounts to save playlists. (3) Emotion detection from voice/face. (4) Collaborative filtering using listening history. (5) Multi-language support (Tamil, Telugu, Punjabi). (6) Daily mood tracking with analytics. (7) Real-time trending songs via web scraping."),
    ]

    for title, body in notes:
        st.markdown(f"""
        <div class="learn-card">
            <div class="learn-title">💡 {title}</div>
            <div class="learn-body">{body}</div>
        </div>
        """, unsafe_allow_html=True)

# ── Tab 4: Viva Q&A ──────────────────────────────────────────────────────────
with tab4:
    st.markdown("### ❓ 20 Viva Questions & Model Answers")

    viva = [
        ("Q1. What is MuseMatch AI and what problem does it solve?",
         "MuseMatch AI is a context-aware music recommendation system that analyzes a user's emotional situation or mood and recommends appropriate songs across Bollywood, Hollywood, and Bengali music. It solves the problem of generic music recommendations — existing apps recommend based on listening history, not how the user feels right now."),
        ("Q2. What API did you use and why?",
         "We used the Google Gemini API (model: gemini-1.5-flash). We chose it because: (1) it's free-tier accessible, (2) it understands cultural context (Bollywood, Bengali music), (3) it supports long-context prompts needed for structured recommendations, and (4) google-generativeai is an easy-to-use Python library."),
        ("Q3. What is prompt engineering? Give an example from your project.",
         "Prompt engineering is writing precise instructions for an LLM to get specific outputs. In MuseMatch, our situation analysis prompt tells Gemini: its role ('You are a music therapist'), the task ('Detect PRIMARY and SECONDARY emotions'), and the exact output format ('PRIMARY EMOTION: [word]'). This structured format makes parsing the response reliable."),
        ("Q4. How do you handle API errors in your code?",
         "In gemini_helper.py, we wrap the API call in a try-except block. If the call fails, we return a string starting with '⚠️ Gemini API Error:'. In each page file, we check if the response starts with '⚠️' and display an st.error() message with instructions to check the API key."),
        ("Q5. How do you keep the API key secure?",
         "The API key is stored in a .env file which is listed in .gitignore so it's never committed to GitHub. We load it using python-dotenv's load_dotenv() function via os.getenv('GEMINI_API_KEY'). On Streamlit Cloud, we use the Secrets management feature instead of .env."),
        ("Q6. What is the difference between temperature 0 and temperature 1 in LLMs?",
         "Temperature controls randomness/creativity. Temperature 0 = the model always picks the most probable next word (factual, deterministic). Temperature 1 = maximum randomness (creative, diverse). In MuseMatch: situation analysis uses 0.7 (balanced), lyric generation uses 0.9 (highly creative), mood playlists use 0.6 (more consistent)."),
        ("Q7. Explain the Streamlit multi-page structure of your app.",
         "Streamlit's multi-page feature works by placing Python files inside a 'pages/' folder. Streamlit automatically creates navigation for each file. app.py is the homepage. pages/Situation_Analyzer.py, Mood_Playlist.py, etc. are separate pages. Each page has its own st.set_page_config() and runs independently."),
        ("Q8. What is Pandas and how do you use it in this project?",
         "Pandas is a Python library for data manipulation using DataFrames (like Excel tables in Python). We use it to: (1) Read songs.csv with pd.read_csv(), (2) Filter songs by mood and language using boolean indexing, (3) Display data with st.dataframe(), and (4) Calculate statistics like df['mood'].nunique()."),
        ("Q9. What is modular programming? How is it applied here?",
         "Modular programming means splitting code into independent, reusable modules. In MuseMatch: utils/gemini_helper.py handles all API logic, utils/recommendation_engine.py handles data operations, and each pages/*.py handles only UI. This means if we change the AI provider, we only modify gemini_helper.py — nothing else breaks."),
        ("Q10. How does your recommendation differ from Netflix/Spotify recommendations?",
         "Netflix/Spotify use collaborative filtering (what similar users liked) and content-based filtering (audio features). MuseMatch uses LLM-based semantic understanding — it reads natural language ('I feel lonely after fighting with my friend') and reasons about emotional needs like a music therapist would. It doesn't need user history."),
        ("Q11. What is the songs.csv dataset? How many songs and what columns?",
         "songs.csv is a curated dataset of 90+ real songs with columns: song_name, artist, language (bollywood/hollywood/bengali), mood (happy/sad/romantic/etc.), genre, and year. It serves as a filterable database for the Mood Playlist page's dataset preview section and provides fast local recommendations without API calls."),
        ("Q12. What is the role of st.session_state in Streamlit?",
         "Streamlit re-runs the entire script on every user interaction. st.session_state is a dictionary that persists data across these re-runs. In Mood_Playlist.py, we use it to remember which mood the user selected: st.session_state['selected_mood'] = label. Without it, the selection would reset every time."),
        ("Q13. Why did you choose Streamlit over Flask or Django?",
         "For an AI portfolio project, Streamlit is ideal because: (1) No HTML/CSS/JS needed — pure Python, (2) Built-in widgets for sliders, text areas, tabs, (3) 1-command deployment on Streamlit Cloud, (4) Fast prototyping — the entire UI takes less code. Flask/Django are better for production APIs but have steeper learning curves."),
        ("Q14. Explain the lyric generation feature. How do you ensure originality?",
         "The lyric generator sends a prompt explicitly stating: 'Do NOT copy any existing lyrics. Take only the emotional feel as inspiration. All words must be 100% original.' The prompt requests specific structure ([VERSE 1], [CHORUS], etc.) and the AI generates new text. Since LLMs generate probabilistically, exact copying is extremely unlikely, and the originality instruction reinforces this."),
        ("Q15. How would you add Spotify integration to this project?",
         "Using the Spotify Web API (via the spotipy Python library): (1) Get a Spotify Developer account and create an app for credentials. (2) Use spotipy.Spotify() to search for songs by name. (3) Get the preview_url from the track object. (4) Embed an st.audio(preview_url) in the song card to make it playable directly in the app."),
        ("Q16. What is the max_tokens parameter in your API call?",
         "max_tokens limits how long the AI's response can be. We set it to 2048 tokens (about 1500 words). For situation analysis with 9 songs + explanations, this is sufficient. For lyric generation we set 1500 tokens. Setting it too low truncates responses; too high wastes API quota and increases latency."),
        ("Q17. How do you parse the AI response in Situation Analyzer?",
         "We search for section markers using str.find(): boll_start = raw.find('BOLLYWOOD SONGS:'). We then slice the string between markers to extract each section. Within each section, we split by newlines and look for lines starting with a digit and period (e.g., '1. Song Name') to identify individual song entries. Lines starting with 'WHY:' are treated as explanations."),
        ("Q18. What are environment variables? Why not hardcode the API key?",
         "Environment variables are key-value pairs stored in the operating system or a .env file, separate from code. Hardcoding API keys in source code is dangerous because: (1) The key gets uploaded to GitHub and exposed publicly, (2) Bots scan GitHub for leaked API keys constantly, (3) Your account could be compromised and incur charges. .env + .gitignore keeps keys local and safe."),
        ("Q19. What is google-generativeai and how do you configure it?",
         "google-generativeai is Google's official Python SDK for Gemini. Configuration: (1) import google.generativeai as genai, (2) genai.configure(api_key=YOUR_KEY), (3) Create model: genai.GenerativeModel('gemini-1.5-flash'), (4) Call: model.generate_content(prompt). The GenerationConfig object lets you control temperature, max_output_tokens, and top_p."),
        ("Q20. What would you improve if you had 2 more weeks?",
         "Priority improvements: (1) Spotify API for real audio previews, (2) User authentication with saved playlists using Firebase, (3) Emotion detection from user's selfie using Google Vision API, (4) Daily mood journal with weekly analytics charts using Plotly, (5) Social feature to share playlists with friends, (6) Bengali and Hindi UI translation, (7) Voice input using Web Speech API."),
    ]

    for q, a in viva:
        with st.expander(q):
            st.markdown(f'<div class="viva-a">{a}</div>', unsafe_allow_html=True)

# ── Tab 5: Future Scope ───────────────────────────────────────────────────────
with tab5:
    st.markdown("### 🔮 Future Scope")
    future_items = [
        ("🎧 Spotify Integration", "Connect to Spotify API to fetch song previews, album art, and direct playlist links."),
        ("👤 User Accounts", "Firebase authentication to save playlists, favorites, and mood history."),
        ("📊 Mood Analytics", "Daily mood tracking dashboard with weekly/monthly emotional trend charts using Plotly."),
        ("🎤 Voice Input", "Allow users to describe their situation by speaking instead of typing."),
        ("🌐 More Languages", "Add Tamil, Telugu, Punjabi, and Marathi song recommendations."),
        ("😊 Facial Emotion Detection", "Use the device camera + Google Vision API to auto-detect user mood."),
        ("🤝 Social Sharing", "Share playlists and lyrics with friends via link or WhatsApp."),
        ("📱 Mobile App", "Convert to a React Native or Flutter app using the Gemini API backend."),
    ]
    for icon_title, desc in future_items:
        st.markdown(f"**{icon_title}** — {desc}")

    st.markdown("---")
    st.markdown("<center><small style='color:#8892b0'>MuseMatch AI · Built with ❤️ · Portfolio Project</small></center>", unsafe_allow_html=True)
