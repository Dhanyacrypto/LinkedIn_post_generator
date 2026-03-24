"""
pages/engagement_analyzer.py
------------------------------
Feature 5 – Score and analyse a LinkedIn post's engagement potential.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db
from utils.helpers import (
    sidebar_nav, require_login, page_header,
    call_openai, apply_theme,
)
from utils.ai_prompts import engagement_analyzer_prompt
import re

st.set_page_config(page_title="Engagement Analyzer · LinkedIn AI", page_icon="📊", layout="wide")
init_db()
apply_theme()

if st.session_state.get('dark_mode', False):
    css = """
<style>
    .score-badge {
        background: linear-gradient(135deg, #0A66C2, #004182);
        color: white; border-radius: 50%;
        width: 90px; height: 90px;
        display: flex; align-items: center; justify-content: center;
        font-size: 32px; font-weight: 800;
        margin: 0 auto 10px;
    }
    .metric-card {
        background: #1E222B;
        border: 1px solid #333;
        border-radius: 10px;
        padding: 14px 16px;
        margin: 6px 0;
        color: #FAFAFA;
    }
</style>
"""
else:
    css = """
<style>
    .score-badge {
        background: linear-gradient(135deg, #0A66C2, #004182);
        color: white; border-radius: 50%;
        width: 90px; height: 90px;
        display: flex; align-items: center; justify-content: center;
        font-size: 32px; font-weight: 800;
        margin: 0 auto 10px;
    }
    .metric-card {
        background: #f8fbff;
        border: 1px solid #d0e4f7;
        border-radius: 10px;
        padding: 14px 16px;
        margin: 6px 0;
    }
</style>
"""

st.markdown(css, unsafe_allow_html=True)

sidebar_nav()
require_login()
page_header("📊 Engagement Analyzer", "Score your LinkedIn post and get actionable improvement tips")

left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("#### 📋 Your LinkedIn Post")
    post_text = st.text_area(
        "Paste the post to analyze",
        placeholder="Paste your LinkedIn post here...",
        height=300,
    )
    analyze_btn = st.button("📊 Analyze Engagement", use_container_width=True, type="primary")

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = ""

if analyze_btn:
    if not post_text.strip():
        st.error("Please paste a LinkedIn post to analyze.")
    else:
        with st.spinner("🤖 Analyzing your post..."):
            st.session_state.analysis_result = call_openai(
                engagement_analyzer_prompt(post_text), temperature=0.3
            )

with right:
    if st.session_state.analysis_result:
        result = st.session_state.analysis_result

        # Try to extract score
        score_match = re.search(r"ENGAGEMENT SCORE:\s*(\d+(?:\.\d+)?)/10", result)
        score = float(score_match.group(1)) if score_match else None

        if score is not None:
            # Visual score
            color = "#22c55e" if score >= 7 else "#f59e0b" if score >= 4 else "#ef4444"
            level = "Excellent! 🔥" if score >= 7 else "Good 👍" if score >= 4 else "Needs Work 🛠️"
            st.markdown(f"""
            <div style="text-align:center;padding:20px 0;">
                <div style="
                    width:110px;height:110px;border-radius:50%;
                    background: {color};
                    display:inline-flex;align-items:center;justify-content:center;
                    font-size:36px;font-weight:900;color:white;
                    box-shadow: 0 4px 20px rgba(0,0,0,0.15);
                ">
                    {score}/10
                </div>
                <p style="margin:10px 0 0;font-size:18px;font-weight:700;color:{color};">
                    {level}
                </p>
            </div>
            """, unsafe_allow_html=True)

            # Progress bar
            st.progress(score / 10)
            st.divider()

        # Display sections
        sections = [
            ("HOOK EFFECTIVENESS",  "🎣 Hook Effectiveness"),
            ("READABILITY",         "📖 Readability"),
            ("EMOTIONAL APPEAL",    "❤️ Emotional Appeal"),
            ("CALL-TO-ACTION",      "📣 Call-To-Action"),
            ("HASHTAG QUALITY",     "#️⃣ Hashtag Quality"),
            ("TOP 3 IMPROVEMENTS",  "🛠️ Top 3 Improvements"),
            ("REWRITTEN HOOK",      "✨ Suggested New Hook"),
        ]

        for key, label in sections:
            pattern = rf"{key}:(.*?)(?=(?:{'|'.join(s for s, _ in sections if s != key)}|$))"
            match = re.search(pattern, result, re.DOTALL | re.IGNORECASE)
            if match:
                content = match.group(1).strip()
                with st.expander(label, expanded=(key in ["HOOK EFFECTIVENESS", "TOP 3 IMPROVEMENTS"])):
                    st.markdown(content)

        # Raw full result toggle
        with st.expander("📄 View Full Raw Analysis"):
            st.text(result)

    else:
        st.markdown("""
        <div style="
            border: 2px dashed #c4d7f4; border-radius: 12px;
            padding: 60px 30px; text-align: center; color: #888;
            margin-top: 40px;
        ">
            <span style="font-size:48px;">📊</span>
            <p style="font-size:16px; margin-top:12px;">
                Paste your post on the left<br>and click <strong>Analyze Engagement</strong>
            </p>
        </div>
        """, unsafe_allow_html=True)
