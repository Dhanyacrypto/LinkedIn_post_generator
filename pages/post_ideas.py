"""
pages/post_ideas.py
--------------------
Feature 4 – Generate LinkedIn content ideas for a given topic.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db
from utils.helpers import (
    sidebar_nav, require_login, page_header,
    call_openai, apply_theme,
)
from utils.ai_prompts import post_ideas_prompt

st.set_page_config(page_title="Post Ideas · LinkedIn AI", page_icon="💡", layout="wide")
init_db()
apply_theme()

if st.session_state.get('dark_mode', False):
    css = """
<style>
    .idea-card {
        background: #1E222B;
        border: 1px solid #333;
        border-radius: 10px;
        padding: 16px 18px;
        margin: 8px 0;
        border-left: 4px solid #0A66C2;
        color: #FAFAFA;
    }
</style>
"""
else:
    css = """
<style>
    .idea-card {
        background: #f8fbff;
        border: 1px solid #d0e4f7;
        border-radius: 10px;
        padding: 16px 18px;
        margin: 8px 0;
        border-left: 4px solid #0A66C2;
    }
</style>
"""

st.markdown(css, unsafe_allow_html=True)

sidebar_nav()
require_login()
page_header("💡 LinkedIn Post Idea Generator", "Stuck for ideas? Get 8 creative content concepts instantly")

st.markdown("#### 🔍 What do you want to post about?")

col1, col2 = st.columns([2, 1])
with col1:
    topic = st.text_input("Topic / Industry / Skill", placeholder="e.g. Python, Product Management, AI, Remote Work")
with col2:
    goal = st.selectbox("Content Goal", [
        "Grow audience", "Share knowledge", "Personal branding",
        "Networking", "Job seeking", "Thought leadership"
    ])

idea_btn = st.button("💡 Generate Ideas", use_container_width=False, type="primary")

if "post_ideas" not in st.session_state:
    st.session_state.post_ideas = ""

if idea_btn:
    if not topic.strip():
        st.error("Please enter a topic first.")
    else:
        extra = f" Goal: {goal}."
        with st.spinner("Generating creative post ideas..."):
            st.session_state.post_ideas = call_openai(post_ideas_prompt(topic) + extra)

if st.session_state.post_ideas:
    st.divider()
    st.markdown("#### 🎯 Your LinkedIn Content Ideas")

    # Parse numbered items and render as cards
    lines = st.session_state.post_ideas.strip().split("\n")
    current_idea = []
    ideas = []

    for line in lines:
        if line.strip() and line.strip()[0].isdigit() and "." in line[:3]:
            if current_idea:
                ideas.append("\n".join(current_idea))
            current_idea = [line]
        elif line.strip():
            current_idea.append(line)

    if current_idea:
        ideas.append("\n".join(current_idea))

    if ideas:
        for idea in ideas:
            st.markdown(
                f'<div class="idea-card"><p style="margin:0;line-height:1.6;color:#1a1a1a;">{idea}</p></div>',
                unsafe_allow_html=True
            )
    else:
        # Fallback: raw text
        st.markdown(st.session_state.post_ideas)

    st.divider()
    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("🔄 Generate More Ideas", key="regen_ideas"):
            with st.spinner("Generating..."):
                st.session_state.post_ideas = call_openai(post_ideas_prompt(topic))
            st.rerun()
    with col_b:
        st.download_button(
            "⬇️ Download Ideas",
            data=st.session_state.post_ideas,
            file_name="linkedin_post_ideas.txt",
            mime="text/plain",
        )

    # Quick link to generator
    st.info("💡 See an idea you love? Head to the **Post Generator** to write it!")
    st.page_link("pages/topic_generator.py", label="✍️ Go to Post Generator →")
