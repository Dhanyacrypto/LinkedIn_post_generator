"""
pages/login.py
--------------
User login page.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.database import init_db, authenticate_user
from utils.helpers import sidebar_nav, is_logged_in, apply_theme

st.set_page_config(page_title="Login · LinkedIn AI", page_icon="🔵", layout="centered")
init_db()
apply_theme()

# ── Page-specific CSS ──────────────────────────────────────────────────────────
if not st.session_state.get('dark_mode', False):
    st.markdown("""
<style>
    .stButton > button {
        width: 100%;
        padding: 0.5rem; margin-top: 6px;
    }
</style>
""", unsafe_allow_html=True)

sidebar_nav()

# If already logged in, skip to dashboard
if is_logged_in():
    st.switch_page("pages/dashboard.py")

# ── Centered login card ────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.session_state.get('dark_mode', False):
        branding_html = """
        <div style="text-align:center; padding: 30px 0 10px;">
            <span style="font-size:48px;">🔵</span>
            <h1 style="color:#0A66C2; margin:8px 0 4px; font-size:28px;">LinkedIn AI Generator</h1>
            <p style="color:#CCC; font-size:15px;">Sign in to your account</p>
        </div>
        """
    else:
        branding_html = """
        <div style="text-align:center; padding: 30px 0 10px;">
            <span style="font-size:48px;">🔵</span>
            <h1 style="color:#0A66C2; margin:8px 0 4px; font-size:28px;">LinkedIn AI Generator</h1>
            <p style="color:#666; font-size:15px;">Sign in to your account</p>
        </div>
        """
    st.markdown(branding_html, unsafe_allow_html=True)

    with st.container(border=True):
        st.markdown("### 🔑 Welcome Back")
        email    = st.text_input("Email address", placeholder="you@example.com")
        password = st.text_input("Password",      type="password", placeholder="••••••••")

        if st.button("Login", use_container_width=True):
            if not email or not password:
                st.error("Please enter both email and password.")
            else:
                user = authenticate_user(email.strip().lower(), password)
                if user:
                    st.session_state["user"] = user
                    st.success(f"Welcome back, {user['name']}! 🎉")
                    st.switch_page("pages/dashboard.py")
                else:
                    st.error("Invalid email or password. Please try again.")

        st.markdown("---")
        st.markdown(
            "<p style='text-align:center;color:#555;font-size:14px;'>"
            "Don't have an account? </p>",
            unsafe_allow_html=True
        )
        st.page_link("pages/signup.py", label="✏️ Create a free account →")

    # API key setup hint
    st.info(
        "💡 **Tip:** You need a Groq API key to use the AI features. "
        "Get one free at console.groq.com — enter it once on any generator page "
        "and it will be remembered for the session."
    )
