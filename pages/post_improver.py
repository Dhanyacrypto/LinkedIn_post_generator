"""
pages/post_improver.py
-----------------------
Feature 3 – Rewrite and improve an existing LinkedIn post.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, save_post
from utils.helpers import (
    sidebar_nav, require_login, current_user, page_header,
    call_openai, post_card, copy_button, download_button, apply_theme,
)
from utils.ai_prompts import post_improver_prompt

st.set_page_config(page_title="Post Improver · LinkedIn AI", page_icon="⚡", layout="wide")
init_db()
apply_theme()

sidebar_nav()
require_login()
user = current_user()

page_header(
    "⚡ LinkedIn Post Improver",
    "Paste any post and get an AI-improved, more engaging version"
)

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("#### 📋 Your Original Post")
    original_post = st.text_area(
        "Paste your LinkedIn post here",
        placeholder="Paste the post you want to improve...",
        height=300,
    )

    # Improvement focus
    st.markdown("#### 🎯 Improvement Focus")
    focus_options = st.multiselect(
        "What to focus on?",
        ["Better Hook", "More Engaging", "More Professional",
         "Shorter & Punchier", "Better Structure", "Add Emojis", "Better CTA"],
        default=["Better Hook", "More Engaging", "Better Structure"],
    )

    improve_btn = st.button("⚡ Improve My Post", use_container_width=True, type="primary")

if "improved_post" not in st.session_state:
    st.session_state.improved_post = ""

if improve_btn:
    if not original_post.strip():
        st.error("Please paste your LinkedIn post first.")
    else:
        # Enhance the prompt with focus options
        extra = ""
        if focus_options:
            extra = f"\n\nFocus especially on: {', '.join(focus_options)}."

        with st.spinner("⚡ Improving your post..."):
            prompt = post_improver_prompt(original_post) + extra
            st.session_state.improved_post = call_openai(prompt)

with right:
    if st.session_state.improved_post:
        st.markdown("#### ✨ Improved LinkedIn Post")
        post_card(st.session_state.improved_post, "Improved Version")
        copy_button(st.session_state.improved_post, key="copy_improved")
        download_button(st.session_state.improved_post, "improved_post.txt")

        col_r, col_s = st.columns(2)
        with col_r:
            if st.button("🔄 Re-Improve", key="regen_improved"):
                with st.spinner("Re-improving..."):
                    st.session_state.improved_post = call_openai(post_improver_prompt(original_post))
                st.rerun()
        with col_s:
            if st.button("💾 Save Improved Post", key="save_improved"):
                save_post(user["id"], st.session_state.improved_post, "Improved Post")
                st.success("Saved! ✅")

        # Side-by-side comparison
        st.divider()
        with st.expander("🔍 Compare: Original vs Improved"):
            c1, c2 = st.columns(2)
            with c1:
                st.markdown("**Original**")
                st.text_area("", original_post, height=250, label_visibility="collapsed", disabled=True)
            with c2:
                st.markdown("**Improved**")
                st.text_area("", st.session_state.improved_post, height=250, label_visibility="collapsed", disabled=True)
    else:
        st.markdown("""
        <div style="
            border: 2px dashed #c4d7f4; border-radius: 12px;
            padding: 60px 30px; text-align: center; color: #888;
            margin-top: 40px;
        ">
            <span style="font-size:48px;">⚡</span>
            <p style="font-size:16px; margin-top:12px;">
                Paste your post on the left<br>and click <strong>Improve My Post</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
