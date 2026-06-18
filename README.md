# 🎵 MuseMatch AI

> **Context-aware music recommendation powered by Google Gemini AI**

MuseMatch AI understands your life situation or mood and recommends emotionally resonant songs across **Bollywood, Hollywood, and Bengali** music — instantly.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🧠 Situation Analyzer | Describe your life moment → AI detects emotions → recommends 9 songs |
| 🎭 Mood Playlist | Select a mood → curated 15-song playlist with metadata |
| ✍️ Lyric Generator | Reference song + theme → 100% original AI-written lyrics |
| 📊 Song Database | 90+ real songs across 3 languages, filterable |

---

## 🚀 Quick Start (Local Setup)

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/MuseMatch_AI.git
cd MuseMatch_AI
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Get your Gemini API key (FREE)
1. Go to https://aistudio.google.com/app/apikey
2. Sign in with your Google account
3. Click **"Create API Key"**
4. Copy the key

### 5. Set up environment variables
```bash
# Create .env file (copy from template)
cp .env.example .env

# Open .env and paste your key
# GEMINI_API_KEY=AIza...your_key_here
```

### 6. Run the app
```bash
streamlit run app.py
```

The app opens at **http://localhost:8501** 🎉

---

## ☁️ Deploy to Streamlit Cloud (Free)

### Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Initial commit: MuseMatch AI"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/MuseMatch_AI.git
git push -u origin main
```

> ⚠️ Make sure `.env` is in `.gitignore` BEFORE pushing!

### Step 2: Create .gitignore
```
.env
__pycache__/
*.pyc
venv/
.DS_Store
```

### Step 3: Deploy on Streamlit Cloud
1. Go to https://share.streamlit.io
2. Sign in with GitHub
3. Click **"New app"**
4. Select your repository → Branch: `main` → Main file: `app.py`
5. Click **"Advanced settings"** → **Secrets**
6. Add your secret:
   ```
   GEMINI_API_KEY = "AIza...your_key_here"
   ```
7. Click **"Deploy!"**

Your app is live in ~2 minutes! 🚀

---

## 📁 Project Structure

```
MuseMatch_AI/
├── app.py                      ← Homepage & navigation
├── pages/
│   ├── Situation_Analyzer.py   ← Feature 1
│   ├── Mood_Playlist.py        ← Feature 2
│   ├── Lyric_Generator.py      ← Feature 3
│   └── About.py                ← Project info & viva Q&A
├── data/
│   └── songs.csv               ← 90+ songs dataset
├── utils/
│   ├── __init__.py
│   ├── gemini_helper.py        ← API calls & prompt templates
│   └── recommendation_engine.py← Data filtering
├── .env                        ← API key (DO NOT commit)
├── .env.example                ← Template
├── requirements.txt
└── README.md
```

---

## 🛠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| `EnvironmentError: GEMINI_API_KEY not found` | Check your `.env` file has the key without quotes |
| `ModuleNotFoundError: google.generativeai` | Run `pip install google-generativeai` |
| App runs but AI doesn't respond | Check API key is valid at aistudio.google.com |
| Streamlit Cloud error | Add secret `GEMINI_API_KEY` in app settings |
| `songs.csv not found` | Make sure you're running from the `MuseMatch_AI/` directory |

---

## 🧑‍💻 Tech Stack

- **Python 3.10+**
- **Streamlit** — Web framework
- **Google Gemini 1.5 Flash** — AI engine
- **Pandas** — Data handling
- **python-dotenv** — Environment variable management

---

## 📊 Dataset

`data/songs.csv` contains **90+ real songs** with:
- 30+ Bollywood songs
- 30+ Hollywood songs  
- 30+ Bengali songs

Columns: `song_name, artist, language, mood, genre, year`

---

## 🏆 About This Project

MuseMatch AI is a **B.Sc. Computer Science portfolio project** demonstrating:
- LLM API integration (Gemini)
- Prompt Engineering
- Streamlit web development
- Pandas data handling
- Secure API key management
- Modular Python architecture

---

*Built with ❤️ | Powered by Google Gemini AI*
