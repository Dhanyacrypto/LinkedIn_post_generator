"""
pages/style_trainer.py
-----------------------
Feature 6 – Analyse 3-5 user posts to build a personal style profile.
The profile is stored in the DB and used by the Post Generator.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, save_style_profile, get_style_profile
from utils.helpers import (
    sidebar_nav, require_login, current_user, page_header,
    call_openai, parse_json_response, apply_theme,
)
from utils.ai_prompts import style_trainer_prompt

st.set_page_config(page_title="Style Trainer · LinkedIn AI", page_icon="🧠", layout="wide")
init_db()
apply_theme()

sidebar_nav()
require_login()
user = current_user()

page_header(
    "🧠 Personal Style Trainer",
    "Paste 3–5 of your previous LinkedIn posts — AI will build your unique writing style profile"
)

# ── Show existing profile if any ──────────────────────────────────────────────
existing = get_style_profile(user["id"])
if existing:
    st.success("✅ You already have a style profile! Training again will update it.")
    with st.expander("📋 Current Style Profile", expanded=True):
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Tone",            existing.get("tone", "—"))
        c2.metric("Emoji Usage",     existing.get("emoji_usage", "—"))
        c3.metric("Structure",       existing.get("structure", "—"))
        c4.metric("Hashtag Count",   existing.get("hashtag_count", "—"))
        c5.metric("Paragraph Style", existing.get("paragraph_style", "—"))
        if existing.get("raw_analysis"):
            st.info(f"📝 **Writing Voice:** {existing['raw_analysis']}")

st.divider()
st.markdown("#### 📝 Enter 3–5 of Your Previous LinkedIn Posts")
st.caption("The more posts you provide, the more accurate your style profile will be.")

# Collect up to 5 post inputs
posts = []
for i in range(1, 6):
    expanded = i <= 3  # first 3 expanded by default
    with st.expander(f"Post #{i} {'(required)' if i <= 3 else '(optional)'}", expanded=expanded):
        post = st.text_area(
            f"LinkedIn Post #{i}",
            placeholder=f"Paste your LinkedIn post #{i} here...",
            height=150,
            key=f"style_post_{i}",
            label_visibility="collapsed",
        )
        if post.strip():
            posts.append(post.strip())

train_btn = st.button("🧠 Train My Style Profile", use_container_width=False, type="primary")

if train_btn:
    if len(posts) < 3:
        st.error("Please provide at least 3 LinkedIn posts for accurate style analysis.")
    else:
        combined = "\n\n--- POST SEPARATOR ---\n\n".join(
            [f"POST {i+1}:\n{p}" for i, p in enumerate(posts)]
        )

        with st.spinner("🤖 Analysing your writing style... (this may take 10–20 seconds)"):
            raw_result = call_openai(style_trainer_prompt(combined), temperature=0.2)

        # Parse JSON
        profile = parse_json_response(raw_result)

        if profile and "tone" in profile:
            # Save to DB
            save_style_profile(user["id"], profile)
            st.success("✅ Style profile saved! Future posts will automatically match your style.")
            st.balloons()

            # Display profile
            st.divider()
            st.markdown("#### 🎯 Your Personal Style Profile")

            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                <div class="profile-badge">
                    <span style="font-size:28px;">🎭</span>
                    <div>
                        <div class="profile-label">Tone</div>
                        <div class="profile-value">{profile.get('tone', '—')}</div>
                    </div>
                </div>""", unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="profile-badge">
                    <span style="font-size:28px;">😊</span>
                    <div>
                        <div class="profile-label">Emoji Usage</div>
                        <div class="profile-value">{profile.get('emoji_usage', '—')}</div>
                    </div>
                </div>""", unsafe_allow_html=True)

            with col3:
                st.markdown(f"""
                <div class="profile-badge">
                    <span style="font-size:28px;">🏗️</span>
                    <div>
                        <div class="profile-label">Structure</div>
                        <div class="profile-value">{profile.get('structure', '—')}</div>
                    </div>
                </div>""", unsafe_allow_html=True)

            col4, col5 = st.columns(2)
            with col4:
                st.metric("Hashtag Count",   profile.get("hashtag_count", "—"))
            with col5:
                st.metric("Paragraph Style", profile.get("paragraph_style", "—"))

            if profile.get("raw_analysis"):
                st.markdown("#### 📝 Your Writing Voice")
                st.info(profile["raw_analysis"])

            st.markdown("---")
            st.success(
                "🚀 Your style profile is now active! "
                "Head to the **Post Generator** — it will automatically write in your style."
            )
            st.page_link("pages/topic_generator.py", label="✍️ Generate a Styled Post →")
        else:
            st.error(
                "Could not parse the style profile. Raw output below — "
                "try again or paste more varied posts."
            )
            st.text(raw_result)
