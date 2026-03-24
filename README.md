# 🔵 AI LinkedIn Post Generator — Complete Project

A **multi-page Streamlit web application** that uses **Groq's ultra-fast LLM API**
(Llama 3.3 70B) to help professionals write, improve, and manage LinkedIn posts —
with a personal style trainer that learns *your* writing voice.

---

## 📸 Application Pages

| Page | Description |
|------|-------------|
| 🔑 Login / Signup | Secure auth with hashed passwords (SQLite) |
| 🏠 Dashboard | Feature cards grid + stats + style profile summary |
| ✍️ Post Generator | Topic → full post with 5 AI tools in tabs |
| 🎨 Style Generator | Clone the style of any LinkedIn post |
| ⚡ Post Improver | Rewrite + side-by-side comparison |
| 💡 Post Ideas | 8 creative content concepts |
| 📊 Engagement Analyzer | Score (0–10) + hook/readability/CTA breakdown |
| 🧠 Style Trainer | Analyse 3–5 posts → build personal style profile |
| 💾 Saved Posts | Full library with copy / download / bulk export |

---

## 📁 Project Structure

```
linkedin_ai_generator/
│
├── app.py                          ← Entry point (init DB + route to login/dashboard)
├── requirements.txt                ← pip dependencies
├── .gitignore
│
├── .streamlit/
│   ├── config.toml                 ← LinkedIn blue Streamlit theme
│   └── secrets.toml.template       ← Copy → secrets.toml, add your API key
│
├── database/
│   ├── __init__.py
│   └── database.py                 ← All SQLite operations (users, posts, profiles)
│
├── utils/
│   ├── __init__.py
│   ├── ai_prompts.py               ← Every prompt template in one place
│   └── helpers.py                  ← Groq wrapper, UI components, session utils
│
└── pages/                          ← Streamlit multi-page routing
    ├── __init__.py
    ├── login.py
    ├── signup.py
    ├── dashboard.py
    ├── topic_generator.py
    ├── sample_post_generator.py
    ├── post_improver.py
    ├── post_ideas.py
    ├── engagement_analyzer.py
    ├── style_trainer.py
    └── saved_posts.py
```

---

## 🚀 Quick Start

### 1 — Clone / download the project

```bash
git clone https://github.com/your-username/linkedin_ai_generator.git
cd linkedin_ai_generator
```

### 2 — Create a virtual environment (recommended)

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3 — Install dependencies

```bash
pip install -r requirements.txt
```

### 4 — Add your Groq API key

**Option A — Streamlit secrets file (recommended):**

```bash
cp .streamlit/secrets.toml.template .streamlit/secrets.toml
# Edit secrets.toml and replace the placeholder with your real Groq key
```

**Option B — In-app input:**
Skip the secrets file entirely. On any generator page you'll see a
"Enter your Groq API Key" expander. Paste your key there once per session.

### 5 — Run the app

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`

---

## 🔑 Getting a Groq API Key (Free)

1. Visit [console.groq.com](https://console.groq.com)
2. Create a free account or log in
3. Go to **API Keys** → **Create API Key**
4. Copy the key (starts with `gsk_`)
5. Add it to `.streamlit/secrets.toml` or paste it in-app

> **Cost:** Groq offers a **free tier** with generous rate limits.
> The app uses `llama-3.3-70b-versatile` by default — blazing fast (500+ tokens/sec)
> and completely free for personal/student use.

---

## 🧪 Example Test Inputs

### Topic-Based Post Generator

| Field | Example |
|-------|---------|
| Topic | Machine Learning |
| Event | Attended PyData Chennai 2025 |
| Organization | IIT Madras |
| Key Learnings | LLMs, RAG pipelines, prompt engineering |
| Tone | Inspirational |
| Length | Medium |
| Audience | Data Scientists & ML Engineers |

### Sample Style Generator

Paste any LinkedIn post you admire, then fill in:

| Field | Example |
|-------|---------|
| Your Event | AWS Summit 2025 |
| Organization | Amazon Web Services |
| Topics | Serverless, CloudFormation, Lambda |
| Experience | Met 300+ cloud engineers |
| Takeaway | The future is event-driven architecture |

### Style Trainer

Paste 3–5 of your own previous LinkedIn posts.
The AI will detect your:
- Tone (Inspirational / Professional / Conversational…)
- Emoji usage (None / Low / Medium / High)
- Structure (Storytelling / Bullet-points / Listicle…)
- Hashtag count range
- Paragraph style

Once trained, all future posts from the **Post Generator** will automatically
match your personal writing voice.

---

## 🏗️ Database Schema

```sql
-- Users
CREATE TABLE users (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    name     TEXT    NOT NULL,
    email    TEXT    NOT NULL UNIQUE,
    password TEXT    NOT NULL          -- SHA-256 hashed
);

-- Saved posts
CREATE TABLE saved_posts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id    INTEGER NOT NULL,
    title      TEXT,
    content    TEXT    NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- Personal style profiles
CREATE TABLE style_profiles (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id         INTEGER NOT NULL UNIQUE,
    tone            TEXT,
    emoji_usage     TEXT,
    structure       TEXT,
    hashtag_count   TEXT,
    paragraph_style TEXT,
    raw_analysis    TEXT,
    updated_at      DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

---

## 🤖 AI Prompt Templates (Summary)

| Prompt | File location | Purpose |
|--------|--------------|---------|
| `topic_post_prompt` | `utils/ai_prompts.py` | Full post from topic inputs |
| `topic_post_variations_prompt` | same | 2 alternative versions of a post |
| `sample_style_prompt` | same | Clone style from a sample post |
| `post_improver_prompt` | same | Rewrite for engagement |
| `post_ideas_prompt` | same | 8 content ideas |
| `engagement_analyzer_prompt` | same | Score + structured feedback |
| `style_trainer_prompt` | same | Extract JSON style profile |
| `hook_generator_prompt` | same | 3 opening hooks |
| `hashtag_generator_prompt` | same | 10 relevant hashtags |
| `cta_generator_prompt` | same | 5 call-to-action phrases |

---

## 🔒 Security Notes

- Passwords are **SHA-256 hashed** before storage — plain-text passwords are never saved.
- The Groq API key is stored in `st.secrets` (file) or `st.session_state` (in-app) — never in the database.
- The `.gitignore` excludes `secrets.toml` and the SQLite database file.
- For production, upgrade to **bcrypt** for password hashing (`pip install bcrypt`).

---

## 🛠️ Extending the Project

| Idea | How |
|------|-----|
| **Better password hashing** | Replace `hashlib.sha256` with `bcrypt` |
| **Google OAuth login** | Use `streamlit-google-auth` package |
| **Post scheduling** | Integrate LinkedIn API v2 to post directly |
| **Image suggestions** | Add DALL-E prompt generation for post images |
| **Analytics dashboard** | Track which posts performed best |
| **Multi-language** | Add a language selector; pass it to prompts |
| **Batch generation** | Generate 30 days of posts in one click |
| **Export to PDF** | Use `reportlab` to export the post library |
| **Deploy online** | Push to GitHub → deploy free on Streamlit Cloud |

---

## ☁️ Deploy to Streamlit Cloud (Free)

1. Push the project to a **public GitHub repository**
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **New app** → connect your GitHub repo → set main file to `app.py`
4. In **Advanced settings → Secrets**, add:
   ```toml
   OPENAI_API_KEY = "sk-your-real-key"
   ```
5. Click **Deploy** — your app is live in 2 minutes!

---

## 📝 License

MIT — free to use, modify, and distribute.

---

## 🙏 Credits

Built with:
- [Streamlit](https://streamlit.io) — Python web app framework
- [Groq API](https://console.groq.com) — Llama 3.3 70B for ultra-fast text generation (free tier available)
- [SQLite](https://sqlite.org) — lightweight local database
