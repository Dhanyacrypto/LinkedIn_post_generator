"""
pages/sample_post_generator.py
--------------------------------
Feature 2 – Generate a new post in the style of a sample post.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, save_post
from utils.helpers import (
    sidebar_nav, require_login, current_user, page_header,
    call_openai, post_card, copy_button, download_button, apply_theme,
)
from utils.ai_prompts import sample_style_prompt

st.set_page_config(page_title="Style Generator · LinkedIn AI", page_icon="🎨", layout="wide")
init_db()
apply_theme()

sidebar_nav()
require_login()
user = current_user()

page_header(
    "🎨 Sample Style Generator",
    "Paste a LinkedIn post you admire — the AI will clone its style for your content"
)

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("#### 📌 Step 1 — Paste the Sample Post")
    sample_post = st.text_area(
        "Sample LinkedIn post to clone the style from",
        placeholder="Paste any LinkedIn post here — the AI will learn its tone, structure, emojis, and formatting...",
        height=200,
    )

    st.markdown("#### ✏️ Step 2 — Your Content Details")
    event        = st.text_input("Your Event / Achievement", placeholder="e.g. Attended AWS Summit 2025")
    organization = st.text_input("Organization / College",   placeholder="e.g. Amazon, VIT")
    topics       = st.text_input("Topics / Skills Covered",  placeholder="e.g. Cloud, Serverless, DevOps")
    experience   = st.text_area("Your Personal Experience",  placeholder="What did you experience?", height=80)
    takeaway     = st.text_input("Key Takeaway",             placeholder="What's the biggest lesson?")

    generate_btn = st.button("🎨 Generate Styled Post", use_container_width=True, type="primary")

if "styled_post" not in st.session_state:
    st.session_state.styled_post = ""

if generate_btn:
    if not sample_post:
        st.error("Please paste a sample LinkedIn post to analyse.")
    elif not event:
        st.error("Please enter at least your event/achievement.")
    else:
        with st.spinner("🤖 Analysing style and generating post..."):
            prompt = sample_style_prompt(sample_post, event, organization, topics, experience, takeaway)
            st.session_state.styled_post = call_openai(prompt)

with right:
    if st.session_state.styled_post:
        st.markdown("#### 🌟 Styled LinkedIn Post")
        post_card(st.session_state.styled_post, "Style-Matched Post")
        copy_button(st.session_state.styled_post, key="copy_styled")
        download_button(st.session_state.styled_post, "styled_post.txt")

        col_r, col_s = st.columns(2)
        with col_r:
            if st.button("🔄 Regenerate", key="regen_styled"):
                with st.spinner("Regenerating..."):
                    prompt = sample_style_prompt(sample_post, event, organization, topics, experience, takeaway)
                    st.session_state.styled_post = call_openai(prompt)
                st.rerun()
        with col_s:
            if st.button("💾 Save Post", key="save_styled"):
                save_post(user["id"], st.session_state.styled_post, f"Styled — {event}")
                st.success("Saved! ✅")

        # Show what style was detected
        with st.expander("🔍 Style Analysis Hint"):
            st.info(
                "The AI analysed the sample post's:\n"
                "- **Tone & voice** (formal vs conversational)\n"
                "- **Hook pattern** (question, statement, statistic)\n"
                "- **Emoji density**\n"
                "- **Hashtag style**\n"
                "- **Paragraph length & rhythm**\n\n"
                "Then rewrote using YOUR content in that exact style."
            )
    else:
        st.markdown("""
        <div style="
            border: 2px dashed #c4d7f4; border-radius: 12px;
            padding: 60px 30px; text-align: center; color: #888;
            margin-top: 40px;
        ">
            <span style="font-size:48px;">🎨</span>
            <p style="font-size:16px; margin-top:12px;">
                Paste a sample post & your details,<br>then click <strong>Generate Styled Post</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
