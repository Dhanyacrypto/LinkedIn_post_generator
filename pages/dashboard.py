"""
pages/dashboard.py
------------------
Main dashboard showing all feature cards.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, get_saved_posts, get_style_profile
from utils.helpers import sidebar_nav, require_login, current_user, page_header, apply_theme

st.set_page_config(page_title="Dashboard · LinkedIn AI", page_icon="🔵", layout="wide")
init_db()
apply_theme()

if st.session_state.get('dark_mode', False):
    css = """
<style>
    .feature-card {
        background: #1E222B;
        border: 1px solid #333;
        border-radius: 14px;
        padding: 22px 20px;
        text-align: center;
        cursor: pointer;
        transition: all 0.25s ease;
        box-shadow: 0 2px 8px rgba(0,0,0,0.3);
        height: 160px;
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
        color: #FAFAFA;
    }
    .feature-card:hover {
        box-shadow: 0 6px 24px rgba(10,102,194,0.18);
        transform: translateY(-4px);
        border-color: #0A66C2;
    }
    .feature-icon { font-size: 36px; margin-bottom: 8px; }
    .feature-title { font-weight: 700; color: #FAFAFA; font-size: 15px; }
    .feature-desc  { color: #CCC; font-size: 12px; margin-top: 4px; }
    .stat-card {
        background: linear-gradient(135deg, #0A66C2, #004182);
        color: white; border-radius: 12px;
        padding: 18px 20px; text-align: center;
    }
    .stat-number { font-size: 32px; font-weight: 800; }
    .stat-label  { font-size: 13px; opacity: 0.85; }
    #MainMenu, footer, header { visibility: hidden; }
</style>
"""
else:
    css = """
<style>
    .feature-card {
        background: white;
        border: 1px solid #e0ebf8;
        border-radius: 14px;
        padding: 22px 20px;
        text-align: center;
        cursor: pointer;
        transition: all 0.25s ease;
        box-shadow: 0 2px 8px rgba(10,102,194,0.06);
        height: 160px;
        display: flex; flex-direction: column;
        align-items: center; justify-content: center;
    }
    .feature-card:hover {
        box-shadow: 0 6px 24px rgba(10,102,194,0.18);
        transform: translateY(-4px);
        border-color: #0A66C2;
    }
    .feature-icon { font-size: 36px; margin-bottom: 8px; }
    .feature-title { font-weight: 700; color: #1a1a1a; font-size: 15px; }
    .feature-desc  { color: #666; font-size: 12px; margin-top: 4px; }
    .stat-card {
        background: linear-gradient(135deg, #0A66C2, #004182);
        color: white; border-radius: 12px;
        padding: 18px 20px; text-align: center;
    }
    .stat-number { font-size: 32px; font-weight: 800; }
    .stat-label  { font-size: 13px; opacity: 0.85; }
    #MainMenu, footer, header { visibility: hidden; }
    .stButton > button {
        background-color: #0A66C2; color: white; border: none;
        border-radius: 8px; font-weight: 600;
        padding: 0.4rem 1.2rem;
    }
    .stButton > button:hover { background-color: #004182; }
</style>
"""

st.markdown(css, unsafe_allow_html=True)

sidebar_nav()
require_login()

user = current_user()
saved_posts = get_saved_posts(user["id"])
style_profile = get_style_profile(user["id"])

# ── Welcome banner ─────────────────────────────────────────────────────────────
st.markdown(f"""
<div style="
    background: linear-gradient(135deg, #0A66C2 0%, #004182 100%);
    color: white; border-radius: 16px;
    padding: 28px 32px; margin-bottom: 24px;
">
    <h1 style="margin:0;font-size:26px;">
        👋 Welcome back, {user.get('name', 'there')}!
    </h1>
    <p style="margin:6px 0 0;opacity:0.9;font-size:15px;">
        Your LinkedIn content studio — generate, improve & save professional posts with AI.
    </p>
</div>
""", unsafe_allow_html=True)

# ── Stats row ──────────────────────────────────────────────────────────────────
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">{len(saved_posts)}</div>
        <div class="stat-label">💾 Posts Saved</div>
    </div>""", unsafe_allow_html=True)
with c2:
    has_profile = "✅ Active" if style_profile else "❌ Not Set"
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number" style="font-size:22px;">{has_profile}</div>
        <div class="stat-label">🧠 Style Profile</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="stat-card">
        <div class="stat-number">9</div>
        <div class="stat-label">🛠️ AI Tools Available</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown("### 🛠️ Your AI Toolkit")

# ── Feature cards ──────────────────────────────────────────────────────────────
FEATURES = [
    ("✍️", "Post Generator",      "Generate posts from a topic",       "pages/topic_generator.py"),
    ("🎨", "Style Generator",     "Clone a post style",                 "pages/sample_post_generator.py"),
    ("⚡", "Post Improver",       "Enhance an existing post",           "pages/post_improver.py"),
    ("💡", "Post Ideas",          "Get content inspiration",            "pages/post_ideas.py"),
    ("📊", "Engagement Analyzer", "Score your post engagement",         "pages/engagement_analyzer.py"),
    ("🧠", "Style Trainer",       "Build your personal style profile",  "pages/style_trainer.py"),
    ("💾", "Saved Posts",         "View & manage saved posts",          "pages/saved_posts.py"),
]

cols = st.columns(4)
for i, (icon, title, desc, page) in enumerate(FEATURES):
    with cols[i % 4]:
        st.markdown(f"""
        <div class="feature-card">
            <div class="feature-icon">{icon}</div>
            <div class="feature-title">{title}</div>
            <div class="feature-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)
        st.page_link(page, label=f"Open {title}")
        st.markdown("<br>", unsafe_allow_html=True)

# ── Style profile summary ──────────────────────────────────────────────────────
if style_profile:
    st.divider()
    st.markdown("### 🧠 Your Personal Style Profile")
    p1, p2, p3, p4, p5 = st.columns(5)
    p1.metric("Tone",            style_profile.get("tone", "—"))
    p2.metric("Emoji Usage",     style_profile.get("emoji_usage", "—"))
    p3.metric("Structure",       style_profile.get("structure", "—"))
    p4.metric("Hashtag Count",   style_profile.get("hashtag_count", "—"))
    p5.metric("Paragraph Style", style_profile.get("paragraph_style", "—"))
    if style_profile.get("raw_analysis"):
        with st.expander("View full style analysis"):
            st.info(style_profile["raw_analysis"])
